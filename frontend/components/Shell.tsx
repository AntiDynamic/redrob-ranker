import Link from "next/link";
import { ArrowDownToLine, BarChart3, GitCompare, Home, PlayCircle, Users } from "lucide-react";

const nav = [
  ["Overview", "/", Home],
  ["Run Ranking", "/run", PlayCircle],
  ["Candidates", "/candidates", Users],
  ["Compare", "/compare", GitCompare],
  ["Evaluation", "/evaluation", BarChart3],
  ["Exports", "/exports", ArrowDownToLine]
] as const;

export function Shell({ children }: { children: React.ReactNode }) {
  return (
    <main className="min-h-screen bg-[radial-gradient(circle_at_top_left,#312e81,transparent_32rem),#020617]">
      <aside className="fixed inset-y-0 left-0 hidden w-72 border-r border-white/10 bg-black/30 p-6 backdrop-blur lg:block">
        <div className="mb-10">
          <p className="text-xs uppercase tracking-[0.3em] text-violet-300">EvidenceGraph</p>
          <h1 className="mt-2 text-2xl font-semibold">Recruiter Intelligence Console</h1>
        </div>
        <nav className="space-y-2">
          {nav.map(([label, href, Icon]) => (
            <Link className="flex items-center gap-3 rounded-xl px-4 py-3 text-slate-300 hover:bg-white/10 hover:text-white" href={href} key={href}>
              <Icon size={18} />
              {label}
            </Link>
          ))}
        </nav>
      </aside>
      <section className="lg:pl-72">
        <header className="sticky top-0 z-10 flex items-center justify-between border-b border-white/10 bg-slate-950/70 px-6 py-4 backdrop-blur">
          <div>
            <p className="text-sm text-slate-400">Rank candidates by evidence of role fit, not keyword overlap.</p>
            <h2 className="text-xl font-semibold">EvidenceGraph Ranker</h2>
          </div>
          <div className="flex gap-3">
            <span className="badge bg-emerald-400/10 text-emerald-200">Demo ready</span>
            <Link href="/exports" className="rounded-xl bg-violet-500 px-4 py-2 font-medium text-white">Export</Link>
          </div>
        </header>
        <div className="p-6">{children}</div>
      </section>
    </main>
  );
}
