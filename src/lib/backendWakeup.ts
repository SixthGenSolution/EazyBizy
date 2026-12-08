/**
 * The report backend runs on Render's free plan, which puts the server to
 * sleep after ~15 minutes without traffic. The first request after that takes
 * roughly 30–60 seconds while it boots. Before any report request we check
 * /health; if the server is asleep we tell the user it is starting and keep
 * checking for up to WAKE_TIMEOUT_MS instead of failing with an error.
 */
import { toast } from "@/hooks/use-toast";
import { API_BASE_URL as BACKEND_URL, API_NOT_CONFIGURED_MESSAGE, REPORT_REQUEST_TIMEOUT_MS } from "@/lib/apiBase";

const WAKE_TIMEOUT_MS = REPORT_REQUEST_TIMEOUT_MS; // 2 min: covers Render free-plan cold starts (~30-60 s)
const POLL_INTERVAL_MS = 3_000;
const QUICK_CHECK_MS = 4_000;
const AWAKE_FOR_MS = 5 * 60_000; // assume still awake for 5 min after a success

let lastAwakeAt = 0;
let pendingWake: Promise<boolean> | null = null;

export class BackendStartingError extends Error {
  constructor() {
    super("The report server is still starting. Please wait a minute and try again.");
    this.name = "BackendStartingError";
  }
}

async function pingHealth(timeoutMs: number): Promise<boolean> {
  try {
    const res = await fetch(`${BACKEND_URL}/health`, {
      cache: "no-store",
      signal: AbortSignal.timeout(timeoutMs),
    });
    return res.ok;
  } catch {
    return false;
  }
}

const sleep = (ms: number) => new Promise((r) => setTimeout(r, ms));

/**
 * Resolve once the backend answers /health. Shows a "Server is starting"
 * message while waiting. Throws BackendStartingError if it never wakes.
 */
export async function ensureBackendAwake(): Promise<void> {
  if (!BACKEND_URL) throw new Error(API_NOT_CONFIGURED_MESSAGE);
  if (Date.now() - lastAwakeAt < AWAKE_FOR_MS) return;
  if (!pendingWake) {
    pendingWake = (async () => {
      if (await pingHealth(QUICK_CHECK_MS)) return true;

      const notice = toast({
        title: "Server is starting, please wait…",
        description: "The report server was asleep. This can take up to a minute the first time.",
        duration: WAKE_TIMEOUT_MS,
      });
      const deadline = Date.now() + WAKE_TIMEOUT_MS;
      try {
        while (Date.now() < deadline) {
          const remaining = deadline - Date.now();
          if (await pingHealth(Math.min(15_000, Math.max(remaining, 1_000)))) return true;
          await sleep(POLL_INTERVAL_MS);
        }
        return false;
      } finally {
        notice.dismiss();
      }
    })().finally(() => {
      pendingWake = null;
    });
  }
  const awake = await pendingWake;
  if (!awake) throw new BackendStartingError();
  lastAwakeAt = Date.now();
}

/** Fire-and-forget ping on page load so the server is usually awake by the time it's needed. */
export function warmUpBackend(): void {
  if (!BACKEND_URL) return;
  pingHealth(WAKE_TIMEOUT_MS).then((ok) => {
    if (ok) lastAwakeAt = Date.now();
  });
}
