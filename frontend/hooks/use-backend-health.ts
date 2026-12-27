"use client";

import { useEffect, useState } from "react";
import { fetchHealth } from "@/lib/api";

export type BackendState = "checking" | "online" | "offline";

const POLL_INTERVAL_MS = 15_000;

export function useBackendHealth(): BackendState {
  const [state, setState] = useState<BackendState>("checking");

  useEffect(() => {
    let active = true;

    const check = async () => {
      const next = await fetchHealth().then(
        () => "online" as const,
        () => "offline" as const,
      );
      if (active) setState(next);
    };

    void check();
    const timer = setInterval(check, POLL_INTERVAL_MS);
    return () => {
      active = false;
      clearInterval(timer);
    };
  }, []);

  return state;
}
