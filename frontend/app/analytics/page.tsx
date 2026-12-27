import type { Metadata } from "next";
import { SectionPage } from "@/components/section-page";
import { sections } from "@/lib/sections";

export const metadata: Metadata = { title: sections.analytics.title };

export default function AnalyticsPage() {
  return <SectionPage id="analytics" />;
}
