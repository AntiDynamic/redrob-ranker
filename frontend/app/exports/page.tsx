import { Shell } from "@/components/Shell";

export default function ExportsPage() {
  return (
    <Shell>
      <div className="card">
        <h3 className="text-2xl font-semibold">Exports</h3>
        <ul className="mt-4 list-disc space-y-2 pl-5 text-slate-300">
          <li>ranked_candidates.json</li>
          <li>ranked_candidates.csv</li>
          <li>evidence_ledgers.json</li>
          <li>battlecards.md</li>
          <li>evaluation_report.md</li>
        </ul>
      </div>
    </Shell>
  );
}
