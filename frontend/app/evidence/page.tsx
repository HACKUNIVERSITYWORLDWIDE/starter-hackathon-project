import type { Metadata } from "next";
import { SectionPage } from "@/components/section-page";
import { sections } from "@/lib/sections";

export const metadata: Metadata = { title: sections.evidence.title };

export default function EvidencePage() {
  return <SectionPage id="evidence" />;
}
