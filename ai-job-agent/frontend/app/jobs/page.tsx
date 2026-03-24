"use client";

import { useMemo, useState } from "react";
import AppShell from "../../components/AppShell";
import { apiPostJson } from "../../lib/api";

type JobMatchItem = {
  job_id: string;
  title?: string | null;
  company?: string | null;
  match_score: number;
  source?: string | null;
};

type JobHuntTriggerResponse = {
  status: string;
  matches: JobMatchItem[];
  meta?: Record<string, unknown>;
};

const mockJobs: JobMatchItem[] = [
  { job_id: "mock-1", title: "Frontend Engineer", company: "Acme", match_score: 92, source: "mock" },
  { job_id: "mock-2", title: "Fullstack Developer", company: "Globex", match_score: 85, source: "mock" },
  { job_id: "mock-3", title: "Software Engineer (AI)", company: "Initech", match_score: 81, source: "mock" },
];

export default function JobsPage() {
  const [query, setQuery] = useState<string>("");
  const [limit, setLimit] = useState<number>(50);
  const [userId] = useState<string>("demo-user");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [jobs, setJobs] = useState<JobMatchItem[]>(mockJobs);
  const [emailLoading, setEmailLoading] = useState(false);
  const [emailError, setEmailError] = useState<string | null>(null);
  const [emailPreview, setEmailPreview] = useState<string | null>(null);

  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase();
    if (!q) return jobs;
    return jobs.filter((j) => `${j.title ?? ""} ${j.company ?? ""}`.toLowerCase().includes(q));
  }, [jobs, query]);

  async function runHunt() {
    setLoading(true);
    setError(null);
    try {
      const res = await apiPostJson<{ user_id: string; query?: string; limit: number }, JobHuntTriggerResponse>(
        "/api/workflows/job-hunt/trigger",
        { user_id: userId, query: query || undefined, limit },
      );
      if (res.status === "not_implemented") throw new Error("Workflow chưa triển khai ở Phase 1");
      setJobs(res.matches);
    } catch (e) {
      setError(e instanceof Error ? e.message : "Có lỗi xảy ra");
    } finally {
      setLoading(false);
    }
  }

  async function draftEmail(jobId: string) {
    setEmailLoading(true);
    setEmailError(null);
    setEmailPreview(null);
    try {
      const res = await apiPostJson<{ user_id: string; job_id: string }, { status: string; draft_id: string | null; preview: string }>(
        "/api/workflows/email/draft",
        { user_id: userId, job_id: jobId },
      );
      if (res.status === "not_implemented") throw new Error("Workflow soạn email chưa triển khai ở Phase 1");
      setEmailPreview(res.preview);
    } catch (e) {
      setEmailError(e instanceof Error ? e.message : "Có lỗi xảy ra");
    } finally {
      setEmailLoading(false);
    }
  }

  return (
    <AppShell>
      <div className="space-y-6">
        <div className="flex flex-col gap-3 md:flex-row md:items-end md:justify-between">
          <div>
            <h1 className="text-3xl font-semibold">Jobs</h1>
            <p className="mt-1 text-sm text-slate-300">Tìm việc phù hợp và bấm Apply để tạo email ứng tuyển ngay.</p>
          </div>

          <div className="flex w-full flex-wrap gap-3 md:w-auto">
            <div className="w-full md:w-72">
              <label className="text-sm text-slate-300">Keyword</label>
              <input
                value={query}
                onChange={(e) => setQuery(e.target.value)}
                className="mt-1 w-full rounded-xl border border-white/10 bg-white/5 px-3 py-2 text-sm text-slate-100 outline-none focus:border-emerald-300"
                placeholder="VD: frontend, data, backend..."
              />
            </div>
            <div className="w-28">
              <label className="text-sm text-slate-300">Limit</label>
              <input
                type="number"
                value={limit}
                onChange={(e) => setLimit(Math.max(1, Math.min(200, Number(e.target.value) || 50)))}
                className="mt-1 w-full rounded-xl border border-white/10 bg-white/5 px-3 py-2 text-sm text-slate-100 outline-none focus:border-emerald-300"
              />
            </div>
            <button
              onClick={runHunt}
              disabled={loading}
              className="h-10 rounded-xl bg-emerald-400 px-4 text-sm font-semibold text-slate-950 disabled:opacity-60"
            >
              {loading ? "Đang săn..." : "Săn việc"}
            </button>
          </div>
        </div>

        {error ? (
          <div className="rounded-xl border border-rose-400/30 bg-rose-400/10 p-3 text-sm text-rose-300">{error}</div>
        ) : null}
        {emailError ? <div className="rounded-xl border border-rose-400/30 bg-rose-400/10 p-3 text-sm text-rose-300">{emailError}</div> : null}

        <div className="grid gap-3">
          <div className="text-xs uppercase tracking-wide text-slate-400">Danh sách công việc</div>
          <div className="grid gap-3">
            {filtered.map((j) => (
              <div key={j.job_id} className="rounded-2xl border border-white/10 bg-white/5 p-4">
                <div className="flex flex-col gap-3 md:flex-row md:items-center md:justify-between">
                  <div>
                    <div className="text-lg font-semibold">{j.title ?? "Untitled"}</div>
                    <div className="text-sm text-slate-300">{j.company ?? "-"}</div>
                  </div>
                  <div className="flex items-center gap-3">
                    <div className="rounded-full bg-cyan-400/20 px-3 py-1 text-sm font-semibold text-cyan-300">
                      Match {Math.round(j.match_score)}%
                    </div>
                  </div>
                </div>
                <div className="mt-4 flex justify-end">
                  <button
                    className="rounded-xl bg-violet-400 px-4 py-2 text-sm font-semibold text-slate-950 disabled:opacity-60"
                    disabled={emailLoading}
                    onClick={() => draftEmail(j.job_id)}
                  >
                    {emailLoading ? "Đang soạn..." : "Apply"}
                  </button>
                </div>
              </div>
            ))}
            {filtered.length === 0 ? (
              <div className="rounded-2xl border border-white/10 bg-white/5 p-4 text-sm text-slate-300">
                Không có job phù hợp với filter.
              </div>
            ) : null}
          </div>
        </div>

        {emailPreview ? (
          <div className="rounded-2xl border border-white/10 bg-white/5 p-4">
            <div className="flex items-center justify-between gap-3">
              <div className="text-sm font-semibold">Email draft (preview)</div>
              <button
                className="rounded-xl border border-white/20 px-3 py-1.5 text-sm font-medium hover:bg-white/10"
                onClick={() => setEmailPreview(null)}
              >
                Đóng
              </button>
            </div>
            <textarea
              className="mt-3 h-56 w-full rounded-xl border border-white/10 bg-slate-900 p-3 text-sm text-slate-100"
              value={emailPreview}
              readOnly
            />
            <div className="mt-3 text-xs text-slate-400">Demo: preview email. Phase sau sẽ lưu draft thật bằng Gmail.</div>
          </div>
        ) : null}
      </div>
    </AppShell>
  );
}

