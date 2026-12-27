import type { Metadata } from "next";
import { SectionPage } from "@/components/section-page";
import { sections } from "@/lib/sections";

export const metadata: Metadata = { title: sections.dashboard.title };

export default function DashboardPage() {
  return <SectionPage id="dashboard" />;
}
