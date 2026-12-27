"use client";

import { useBackendHealth } from "@/hooks/use-backend-health";

const labels = {
  checking: { text: "Checking API", dot: "bg-muted" },
  online: { text: "API online", dot: "bg-ok" },
  offline: { text: "API offline", dot: "bg-danger" },
} as const;

export function BackendStatus() {
  const { text, dot } = labels[useBackendHealth()];

  return (
    <p role="status" className="flex items-center gap-2 px-3 text-sm text-muted">
      <span aria-hidden className={`size-2 rounded-full ${dot}`} />
      {text}
    </p>
  );
}
