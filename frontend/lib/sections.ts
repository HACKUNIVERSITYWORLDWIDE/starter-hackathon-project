export const sections = {
  dashboard: {
    title: "Dashboard",
    summary: "The state of the simulated environment at a glance.",
    planned: ["Key SOC metrics", "Active alerts", "Live stream of simulated events"],
  },
  incidents: {
    title: "Incidents",
    summary: "Every incident with its own ID, priority and full decision history.",
    planned: ["Prioritized incident list", "Incident details", "Timeline of events and analyst decisions"],
  },
  simulator: {
    title: "Simulator",
    summary: "Attack scenarios that generate events for the analyst to investigate.",
    planned: ["Scenario selection", "Start, pause and reset", "Scoring of analyst decisions"],
  },
  evidence: {
    title: "Evidence",
    summary: "Digital evidence, with verified facts kept apart from AI suggestions.",
    planned: ["Evidence browser", "Links between evidence and findings", "Analyst verification"],
  },
  analytics: {
    title: "Analytics",
    summary: "Trends and history across simulations.",
    planned: ["Detection and response times", "Analyst progress", "Snowflake-backed history"],
  },
  reports: {
    title: "Reports",
    summary: "Incident reports built from verified facts.",
    planned: ["Report preview", "Export", "Clearly labelled AI analysis"],
  },
} as const;

export type SectionId = keyof typeof sections;
