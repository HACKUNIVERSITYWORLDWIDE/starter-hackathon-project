import type { Metadata } from "next";
import { SectionPage } from "@/components/section-page";
import { sections } from "@/lib/sections";

export const metadata: Metadata = { title: sections.simulator.title };

export default function SimulatorPage() {
  return <SectionPage id="simulator" />;
}
