import { createRoot } from "react-dom/client";
import App from "./App.tsx";
import "./index.css";
import { warmUpBackend } from "./lib/backendWakeup";

// Wake the report server early (Render free plan sleeps when idle).
warmUpBackend();

createRoot(document.getElementById("root")!).render(<App />);
