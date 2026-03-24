import { Icons } from "../icons";
import type { PageId } from "../types";

type LandingViewProps = {
  setPage: (page: PageId) => void;
};

export default function LandingView({ setPage }: LandingViewProps) {
  return (
    <div className="animate-in slide-in-from-bottom-4 fade-in duration-1000">
      <section className="pb-32 pt-20 text-center">
        <div className="mb-10 inline-flex items-center gap-2 rounded-full border border-emerald-500/20 bg-emerald-500/5 px-4 py-1.5 backdrop-blur-md">
          <span className="relative flex h-2 w-2">
            <span className="absolute inline-flex h-full w-full animate-ping rounded-full bg-emerald-400 opacity-75" />
            <span className="relative inline-flex h-2 w-2 rounded-full bg-emerald-500" />
          </span>
          <span className="text-[10px] font-bold uppercase tracking-[0.2em] text-emerald-400">V2.5 Live: Deep-Match AI</span>
        </div>

        <h1 className="mx-auto max-w-5xl text-6xl font-black leading-[0.9] tracking-tight text-white md:text-8xl lg:text-9xl">
          Nâng tầm sự nghiệp <br />
          <span className="bg-gradient-to-r from-emerald-400 via-emerald-200 to-teal-400 bg-clip-text text-transparent">với trí tuệ AI.</span>
        </h1>

        <p className="mx-auto mt-12 max-w-2xl text-lg font-medium leading-relaxed text-slate-400 md:text-xl">
          Hệ thống tự động hóa săn việc làm, tối ưu hồ sơ và luyện phỏng vấn cá nhân hóa theo tiêu chuẩn Big Tech.
        </p>

        <div className="mt-14 flex flex-col items-center justify-center gap-5 sm:flex-row">
          <button
            onClick={() => setPage("jobs")}
            className="group relative w-full scale-100 overflow-hidden rounded-full p-[2px] transition hover:scale-105 active:scale-95 sm:w-auto"
          >
            <div className="absolute inset-0 bg-gradient-to-r from-emerald-500 to-teal-500" />
            <div className="relative flex items-center justify-center gap-2 rounded-full bg-[#020617] px-10 py-4 text-sm font-bold text-white transition-colors group-hover:bg-transparent group-hover:text-slate-950">
              Khám phá Công việc
              <svg className="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2.5} d="M14 5l7 7m0 0l-7 7m7-7H3" />
              </svg>
            </div>
          </button>
          <button className="w-full rounded-full border border-white/10 bg-white/5 px-10 py-4 text-sm font-bold text-white transition hover:border-white/20 hover:bg-white/10 sm:w-auto">
            Dùng thử Miễn phí
          </button>
        </div>

        <div className="relative mx-auto mt-32 max-w-5xl">
          <div className="absolute -inset-4 rounded-[3rem] bg-gradient-to-b from-emerald-500/20 to-transparent opacity-30 blur-3xl" />
          <div className="group relative aspect-video overflow-hidden rounded-[2.5rem] border border-white/10 bg-slate-900/40 p-3 shadow-2xl backdrop-blur-md">
            <div className="absolute inset-0 bg-gradient-to-tr from-emerald-500/5 to-blue-500/5 opacity-0 transition duration-1000 group-hover:opacity-100" />
            <div className="relative z-10 flex h-full w-full flex-col items-center justify-center rounded-[2rem] border border-white/5 bg-slate-950/50">
              <div className="mb-6 flex items-center gap-2">
                <div className="flex h-10 w-10 animate-bounce items-center justify-center rounded-xl bg-emerald-500/10 text-emerald-400">
                  <Icons.Zap />
                </div>
                <span className="text-xl font-bold tracking-tight text-white">AI Matching Dashboard</span>
              </div>
              <div className="grid w-full max-w-2xl grid-cols-3 gap-6 px-10">
                <div className="h-24 rounded-2xl border border-white/5 bg-white/5" />
                <div className="h-24 rounded-2xl border border-white/5 bg-white/5" />
                <div className="h-24 rounded-2xl border border-white/5 bg-white/5" />
              </div>
            </div>
          </div>
        </div>
      </section>
    </div>
  );
}
