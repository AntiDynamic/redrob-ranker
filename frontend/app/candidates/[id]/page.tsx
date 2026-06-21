import { Shell } from "@/components/Shell";

export default function CandidateDetail({ params }: { params: { id: string } }) {
  return (
    <Shell>
      <div className="grid gap-6 lg:grid-cols-2">
        <section className="card">
          <h3 className="text-2xl font-semibold">{params.id}</h3>
          <p className="mt-3 text-slate-300">Why shortlisted: strong role-fit evidence, proof signals, and realistic hiring feasibility when available in the record.</p>
        </section>
        <section className="card">
          <h3 className="text-xl font-semibold">Risk Radar</h3>
          <p className="mt-3 text-slate-300">Flags keyword stuffing, missing evidence, location mismatch, negative availability, and weak proof behind strong claims.</p>
        </section>
      </div>
    </Shell>
  );
}
