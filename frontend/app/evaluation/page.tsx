import { Shell } from "@/components/Shell";

export default function EvaluationPage() {
  return (
    <Shell>
      <div className="card">
        <h3 className="text-2xl font-semibold">Evaluation Report</h3>
        <p className="mt-3 text-slate-300">If labels exist, the backend calculates Precision@K, Recall@K and NDCG@K. Without labels, reports are clearly marked synthetic/proxy.</p>
      </div>
    </Shell>
  );
}
