import type { ReactNode } from "react";
import { Icons } from "./icons";
import type { PageId } from "./types";

type AppShellProps = {
  children: ReactNode;
  currentPage: PageId;
  setPage: (page: PageId) => void;
};

const navItems: { id: PageId; label: string }[] = [
  { id: "landing", label: "Home" },
  { id: "jobs", label: "Công việc" },
  { id: "cv", label: "Tối ưu CV" },
  { id: "interview", label: "Phỏng vấn AI" },
];

export default function AppShell({ children, currentPage, setPage }: AppShellProps) {
  return (
    <div className="min-h-screen bg-[#020617] font-sans text-slate-200 selection:bg-emerald-500/30 selection:text-emerald-200">
      <div className="pointer-events-none fixed inset-0 z-0 overflow-hidden">
        <div className="animate-pulse-slow absolute -left-[10%] -top-[10%] h-[50%] w-[50%] rounded-full bg-emerald-500/10 blur-[120px]" />
        <div
          className="animate-pulse-slow absolute -right-[5%] top-[20%] h-[40%] w-[40%] rounded-full bg-blue-500/10 blur-[100px]"
          style={{ animationDelay: "2s" }}
        />
        <div className="absolute inset-0 bg-[linear-gradient(to_right,rgba(52,211,153,0.03)_1px,transparent_1px),linear-gradient(to_bottom,rgba(52,211,153,0.03)_1px,transparent_1px)] bg-[size:68px_68px]" />
      </div>

      <header className="sticky top-0 z-50 border-b border-white/5 bg-[#020617]/70 backdrop-blur-2xl">
        <div className="mx-auto flex max-w-7xl items-center justify-between px-6 py-4">
          <button className="flex cursor-pointer items-center gap-3 text-left" onClick={() => setPage("landing")}>
            <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-gradient-to-br from-emerald-400 to-emerald-600 shadow-lg shadow-emerald-500/20">
              <Icons.Zap />
            </div>
            <div>
              <div className="leading-tight text-lg font-bold tracking-tight text-white">Emerald AI</div>
              <div className="text-[10px] font-medium uppercase tracking-widest text-emerald-400/80">Job Agent Pro</div>
            </div>
          </button>

          <nav className="hidden items-center gap-1 rounded-full border border-white/10 bg-white/[0.04] p-1.5 shadow-[inset_0_0_0_1px_rgba(255,255,255,0.03)] backdrop-blur md:flex">
            {navItems.map((item) => (
              <button
                key={item.id}
                onClick={() => setPage(item.id)}
                className={`relative rounded-full px-5 py-2 text-sm font-medium transition-all duration-300 ${
                  currentPage === item.id ? "bg-emerald-500/5 text-emerald-400" : "text-slate-400 hover:bg-white/5 hover:text-white"
                }`}
              >
                {item.label}
                {currentPage === item.id && (
                  <span className="absolute -bottom-1 left-1/2 h-1 w-1 -translate-x-1/2 rounded-full bg-emerald-400 shadow-[0_0_8px_rgba(52,211,153,0.8)]" />
                )}
              </button>
            ))}
          </nav>

          <div className="flex items-center gap-4">
            <button className="hidden text-xs font-semibold text-slate-500 transition hover:text-white sm:block">Hỗ trợ</button>
            <div className="flex h-9 w-9 items-center justify-center rounded-full border border-white/10 bg-gradient-to-tr from-slate-800 to-slate-900 text-xs font-bold text-slate-300 ring-2 ring-emerald-500/20 backdrop-blur">
              JD
            </div>
          </div>
        </div>
      </header>

      <main className="relative z-10 mx-auto max-w-7xl px-6 py-8">{children}</main>

      <footer className="relative z-10 mt-20 border-t border-white/5 bg-[#020617]/50 py-12">
        <div className="mx-auto flex max-w-7xl flex-col items-center justify-between gap-6 px-6 md:flex-row">
          <div className="flex cursor-default items-center gap-2 opacity-50 grayscale transition hover:grayscale-0">
            <div className="h-6 w-6 rounded bg-emerald-500" />
            <span className="text-lg font-bold tracking-tighter text-white">EMERALD.</span>
          </div>
          <div className="text-sm font-medium text-slate-500">© 2024 AI Job Agent. Crafted for the future of work.</div>
          <div className="flex gap-6 text-xs font-bold uppercase tracking-widest text-slate-500">
            <a href="#" className="transition hover:text-emerald-400">
              Twitter
            </a>
            <a href="#" className="transition hover:text-emerald-400">
              GitHub
            </a>
          </div>
        </div>
      </footer>
    </div>
  );
}
