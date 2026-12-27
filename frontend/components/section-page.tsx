import { sections, type SectionId } from "@/lib/sections";

export function SectionPage({ id }: { id: SectionId }) {
  const { title, summary, planned } = sections[id];

  return (
    <div className="max-w-2xl">
      <h1 className="text-3xl font-semibold tracking-tight">{title}</h1>
      <p className="mt-2 text-muted">{summary}</p>
      <section className="mt-8 rounded-md border border-line bg-panel p-5">
        <h2 className="font-medium">Not built yet</h2>
        <p className="mt-1 text-sm text-muted">This section will contain:</p>
        <ul className="mt-3 list-disc space-y-1 pl-5 text-sm">
          {planned.map((item) => (
            <li key={item}>{item}</li>
          ))}
        </ul>
      </section>
    </div>
  );
}
