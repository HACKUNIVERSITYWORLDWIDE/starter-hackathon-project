import type { ReactNode } from "react";
import { BackendStatus } from "@/components/backend-status";
import { MainNav } from "@/components/main-nav";

export function AppShell({ children }: { children: ReactNode }) {
  return (
    <div className="min-h-dvh md:grid md:grid-cols-[13rem_minmax(0,1fr)]">
      <header className="border-b border-line bg-panel p-4 md:sticky md:top-0 md:flex md:h-dvh md:flex-col md:border-r md:border-b-0">
        <div className="flex items-baseline justify-between gap-4 md:block">
          <p className="text-lg font-semibold tracking-wide">SOCMIND</p>
          <p className="text-xs text-muted">Cyber Defense Simulator</p>
        </div>
        <MainNav />
        <div className="mt-3 md:mt-auto">
          <BackendStatus />
        </div>
      </header>
      <main className="p-5 md:p-10">{children}</main>
    </div>
  );
}
