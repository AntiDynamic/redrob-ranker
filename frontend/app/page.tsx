import { Shell } from "@/components/Shell";

export default function Page() {
  const cards = [
    ["Total candidates", "60"],
    ["Shortlisted", "50"],
    ["Average confidence", "82%"],
    ["High risk profiles", "Flagged"],
    ["Runtime", "<1s"]
  ];
  return (
    <Shell>
      <section className="grid gap-4 md:grid-cols-5">
        {cards.map(([label, value]) => (
          <div className="card" key={label}>
            <p className="text-sm text-slate-400">{label}</p>
            <p className="mt-3 text-3xl font-semibold">{value}</p>
          </div>
        ))}
      </section>
      <section className="card mt-6">
        <h3 className="text-2xl font-semibold">What judges see in 10 seconds</h3>
        <p className="mt-3 max-w-3xl text-slate-300">
          EvidenceGraph separates claimed skills from proven work, scores hiring feasibility, exposes risk, and gives recruiters interview-ready evidence ledgers.
        </p>
      </section>
    </Shell>
  );
}
