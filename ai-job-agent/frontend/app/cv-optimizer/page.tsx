"use client";

import { useState } from "react";
import AppShell from "../../components/AppShell";

const apiBase = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

type CvOptimizeResponse = {
  status: string;
  match_score: number | null;
  final_cv_url: string | null;
  iterations: number;
  meta?: Record<string, unknown>;
};

export default function CvOptimizerPage() {
  const [userId] = useState<string>("demo-user");
  const [jobId, setJobId] = useState<string>("mock-job-1");
  const [file, setFile] = useState<File | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<CvOptimizeResponse | null>(null);

  async function optimize() {
    if (!file) return setError("Vui lòng chọn file CV (PDF).");
    setLoading(true);
    setError(null);
    setResult(null);
    try {
      const form = new FormData();
      form.append("user_id", userId);
      form.append("job_id", jobId);
      form.append("cv_file", file);

      const res = await fetch(`${apiBase}/api/workflows/cv-optimize`, {
        method: "POST",
        body: form,
      });
      const json = (await res.json()) as CvOptimizeResponse;
      if (!res.ok) throw new Error(json.meta?.["detail"]?.toString?.() ?? "Có lỗi xảy ra");
      if (json.status === "not_implemented") throw new Error("Workflow tối ưu CV chưa triển khai ở Phase 1");
      setResult(json);
    } catch (e) {
      setError(e instanceof Error ? e.message : "Có lỗi xảy ra");
    } finally {
      setLoading(false);
    }
  }

  return (
    <AppShell>
      <div className="space-y-6">
        <div>
          <h1 className="text-3xl font-semibold">CV Optimizer</h1>
          <p className="mt-1 text-sm text-slate-300">Upload CV PDF, chọn Job ID và hệ thống sẽ tối ưu theo JD.</p>
        </div>

        {error ? <div className="rounded-xl border border-rose-400/30 bg-rose-400/10 p-3 text-sm text-rose-300">{error}</div> : null}

        <div className="rounded-2xl border border-white/10 bg-white/5 p-5">
          <div className="grid gap-4 md:grid-cols-2">
            <div>
              <label className="text-sm text-slate-300">CV (PDF)</label>
              <input
                type="file"
                accept="application/pdf"
                onChange={(e) => setFile(e.target.files?.[0] ?? null)}
                className="mt-1 w-full rounded-xl border border-white/10 bg-white/5 p-2 text-sm text-slate-100"
              />
              <div className="mt-2 text-xs text-slate-400">Gợi ý: dùng CV dung lượng vừa để demo nhanh.</div>
            </div>
            <div>
              <label className="text-sm text-slate-300">Job ID</label>
              <input
                value={jobId}
                onChange={(e) => setJobId(e.target.value)}
                className="mt-1 w-full rounded-xl border border-white/10 bg-white/5 px-3 py-2 text-sm text-slate-100 outline-none focus:border-cyan-300"
                placeholder="VD: job_123"
              />
              <div className="mt-2 text-xs text-slate-400">Bạn có thể dùng `mock-job-1` để test nhanh.</div>
            </div>
          </div>

          <div className="mt-4 flex flex-wrap items-center gap-3">
            <button
              onClick={optimize}
              disabled={loading}
              className="rounded-xl bg-cyan-400 px-4 py-2 text-sm font-semibold text-slate-950 disabled:opacity-60"
            >
              {loading ? "Đang tối ưu..." : "Tối ưu CV"}
            </button>
            <div className="text-sm text-slate-300">
              {loading ? "Đang gọi backend workflow..." : "Sẵn sàng tối ưu theo JD (Phase 2)."}
            </div>
          </div>
        </div>

        {result ? (
          <div className="rounded-2xl border border-white/10 bg-white/5 p-5">
            <div className="text-sm font-semibold">Kết quả</div>
            <div className="mt-2 text-sm text-slate-200">
              Match score: {result.match_score !== null ? `${Math.round(result.match_score)}%` : "-"}
            </div>
            <div className="mt-1 text-sm text-slate-200">Iterations: {result.iterations}</div>
            {result.final_cv_url ? (
              <a
                href={result.final_cv_url}
                target="_blank"
                rel="noreferrer"
                className="mt-4 inline-flex rounded-xl bg-emerald-400 px-4 py-2 text-sm font-semibold text-slate-950"
              >
                Download CV final
              </a>
            ) : (
              <div className="mt-4 text-sm text-slate-400">Chưa có URL download từ backend.</div>
            )}
          </div>
        ) : null}
      </div>
    </AppShell>
  );
}

