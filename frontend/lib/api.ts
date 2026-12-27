import type { Health } from "@/types/api";

const API_URL = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8020";

export async function fetchHealth(): Promise<Health> {
  const response = await fetch(`${API_URL}/api/v1/health`, {
    cache: "no-store",
    signal: AbortSignal.timeout(5_000),
  });
  if (!response.ok) throw new Error(`API responded with ${response.status}`);
  return (await response.json()) as Health;
}
