import type { Metadata } from "next";
import { SectionPage } from "@/components/section-page";
import { sections } from "@/lib/sections";

export const metadata: Metadata = { title: sections.incidents.title };

export default function IncidentsPage() {
  return <SectionPage id="incidents" />;
}
