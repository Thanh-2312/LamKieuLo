import { useState } from "react";
import { Icons } from "../icons";
import type { JobItem } from "../types";

const jobs: JobItem[] = [
  { id: 1, title: "Senior UI/UX Designer", company: "Figma", score: 98, location: "San Francisco, Remote", salary: "$140k - $180k" },
  { id: 2, title: "Lead Frontend Engineer", company: "Linear", score: 92, location: "London, Hybrid", salary: "£90k - £120k" },
  { id: 3, title: "Product Manager", company: "Notion", score: 85, location: "New York, USA", salary: "$130k - $170k" },
  { id: 4, title: "AI Research Scientist", company: "OpenAI", score: 79, location: "San Francisco", salary: "$200k - $300k" },
];

export default function JobsView() {
  const [query, setQuery] = useState("");

  const filteredJobs = jobs.filter((j) => {
    if (!query.trim()) return true;
    const key = `${j.title} ${j.company} ${j.location}`.toLowerCase();
    return key.includes(query.toLowerCase());
  });

  return (
    <div className="animate-in slide-in-from-bottom-4 fade-in mx-auto max-w-4xl space-y-12 duration-700">
      <div className="flex flex-col justify-between gap-8 md:flex-row md:items-end">
        <div className="space-y-3">
          <h1 className="text-5xl font-black tracking-tight text-white md:text-6xl">Săn việc làm</h1>
          <p className="text-lg font-medium text-slate-400">Hệ thống Deep-Match AI đang ưu tiên những cơ hội tốt nhất cho bạn.</p>
        </div>

        <div className="flex w-full items-center gap-3 rounded-full border border-white/10 bg-white/[0.04] p-2 shadow-inner backdrop-blur-xl transition-all focus-within:border-emerald-500/50 md:w-auto">
          <div className="pl-3 text-slate-500">
            <Icons.Search />
          </div>
          <input
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            className="w-full bg-transparent px-2 py-2 text-sm font-medium text-white outline-none md:w-64"
            placeholder="Chức danh, kỹ năng, công ty..."
          />
          <button className="scale-100 rounded-2xl bg-emerald-500 px-6 py-2.5 text-xs font-black uppercase tracking-widest text-slate-950 shadow-lg shadow-emerald-500/20 transition hover:scale-105 hover:bg-emerald-400 active:scale-95">
            Search
          </button>
        </div>
      </div>

      <div className="grid gap-5">
        {filteredJobs.map((j) => (
          <div
            key={j.id}
            className="group relative overflow-hidden rounded-[2.5rem] border border-white/5 bg-white/[0.02] p-8 transition-all duration-500 hover:border-emerald-500/30 hover:bg-white/[0.05] hover:shadow-2xl hover:shadow-emerald-500/5"
          >
            <div className="relative z-10 flex flex-col justify-between gap-6 md:flex-row md:items-center">
              <div className="flex items-center gap-6">
                <div className="flex h-16 w-16 items-center justify-center rounded-2xl border border-white/10 bg-gradient-to-br from-white/5 to-white/[0.01] text-2xl font-black text-emerald-400 transition duration-500 group-hover:scale-110">
                  {j.company.charAt(0)}
                </div>
                <div>
                  <h3 className="text-xl font-bold text-white transition group-hover:text-emerald-400">{j.title}</h3>
                  <div className="mt-2 flex items-center gap-3 text-sm font-medium text-slate-500">
                    <span className="text-slate-300">{j.company}</span>
                    <span className="h-1 w-1 rounded-full bg-slate-700" />
                    <span>{j.location}</span>
                    <span className="h-1 w-1 rounded-full bg-slate-700" />
                    <span className="font-bold text-emerald-500/80">{j.salary}</span>
                  </div>
                </div>
              </div>

              <div className="flex items-center gap-8">
                <div className="text-right">
                  <div className="text-3xl font-black leading-none text-white">{j.score}%</div>
                  <div className="mt-1 text-[10px] font-bold uppercase tracking-[0.2em] text-emerald-500/80">AI Match</div>
                </div>
                <button className="group/btn relative overflow-hidden rounded-full border border-white/10 bg-white/5 px-8 py-4 text-sm font-black text-white transition-all duration-300 hover:text-slate-950">
                  <div className="absolute inset-0 origin-left scale-x-0 bg-white transition-transform duration-300 group-hover/btn:scale-x-100" />
                  <span className="relative z-10">Xem chi tiết</span>
                </button>
              </div>
            </div>
            <div className="pointer-events-none absolute right-0 top-0 h-48 w-48 -translate-y-1/2 translate-x-1/2 rounded-full bg-emerald-500/5 blur-[80px] transition-colors group-hover:bg-emerald-500/10" />
          </div>
        ))}
      </div>
    </div>
  );
}
