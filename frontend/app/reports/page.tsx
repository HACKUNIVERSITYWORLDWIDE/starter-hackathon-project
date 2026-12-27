import type { Metadata } from "next";
import { SectionPage } from "@/components/section-page";
import { sections } from "@/lib/sections";

export const metadata: Metadata = { title: sections.reports.title };

export default function ReportsPage() {
  return <SectionPage id="reports" />;
}
