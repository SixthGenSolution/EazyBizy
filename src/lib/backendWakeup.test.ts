import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";

const toastMock = vi.hoisted(() => {
  const dismiss = vi.fn();
  return { dismiss, toast: vi.fn(() => ({ dismiss })) };
});
vi.mock("@/hooks/use-toast", () => ({ toast: toastMock.toast }));

describe("ensureBackendAwake", () => {
  beforeEach(() => {
    vi.resetModules();
    vi.useFakeTimers();
    toastMock.toast.mockClear();
    toastMock.dismiss.mockClear();
  });
  afterEach(() => {
    vi.useRealTimers();
    vi.unstubAllGlobals();
  });

  it("returns immediately without a notice when the server is awake", async () => {
    vi.stubGlobal("fetch", vi.fn().mockResolvedValue({ ok: true }));
    const { ensureBackendAwake } = await import("./backendWakeup");
    await ensureBackendAwake();
    expect(toastMock.toast).not.toHaveBeenCalled();
  });

  it("shows 'Server is starting' and waits until the server wakes", async () => {
    const fetchMock = vi.fn()
      .mockRejectedValueOnce(new Error("asleep"))
      .mockRejectedValueOnce(new Error("asleep"))
      .mockResolvedValue({ ok: true });
    vi.stubGlobal("fetch", fetchMock);
    const { ensureBackendAwake } = await import("./backendWakeup");
    const done = ensureBackendAwake();
    await vi.advanceTimersByTimeAsync(10_000);
    await done;
    expect(toastMock.toast).toHaveBeenCalledWith(
      expect.objectContaining({ title: "Server is starting, please wait…" }),
    );
    expect(toastMock.dismiss).toHaveBeenCalled();
    expect(fetchMock).toHaveBeenCalledTimes(3);
  });

  it("gives a friendly error if the server never wakes within the wait window", async () => {
    vi.stubGlobal("fetch", vi.fn().mockRejectedValue(new Error("asleep")));
    const { ensureBackendAwake, BackendStartingError } = await import("./backendWakeup");
    const result = ensureBackendAwake().catch((e) => e);
    await vi.advanceTimersByTimeAsync(130_000);
    expect(await result).toBeInstanceOf(BackendStartingError);
  });
});
