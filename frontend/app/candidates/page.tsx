import { Shell } from "@/components/Shell";

const rows = [
  ["1", "SYN_STRONG_SEARCH_001", "94.8", "AI backend evidence with production ranking proof"],
  ["2", "SYN_PLAIN_FIT_002", "90.1", "Plain-language relevance system proof"],
  ["3", "SYN_BACKEND_003", "82.4", "Backend adjacent with good hireability"]
];

export default function CandidatesPage() {
  return (
    <Shell>
      <div className="card overflow-hidden">
        <h3 className="mb-4 text-2xl font-semibold">Candidate Ranking</h3>
        <table className="w-full text-left text-sm">
          <thead className="text-slate-400">
            <tr><th>Rank</th><th>Candidate ID</th><th>Final score</th><th>Main reason</th></tr>
          </thead>
          <tbody>
            {rows.map((row) => (
              <tr className="border-t border-white/10" key={row[1]}>
                {row.map((cell) => <td className="py-4" key={cell}>{cell}</td>)}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </Shell>
  );
}
