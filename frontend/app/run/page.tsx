import { Shell } from "@/components/Shell";

export default function RunPage() {
  return (
    <Shell>
      <div className="card">
        <h3 className="text-2xl font-semibold">Run Ranking</h3>
        <p className="mt-2 text-slate-300">Upload flow is backed by the FastAPI `/api/rank` endpoint. For the deterministic local demo, run `python demo.py` first.</p>
        <button className="mt-6 rounded-xl bg-violet-500 px-5 py-3 font-semibold">Run EvidenceGraph Ranking</button>
      </div>
    </Shell>
  );
}
