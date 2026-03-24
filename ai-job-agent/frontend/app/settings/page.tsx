"use client";

import { useEffect, useState } from "react";
import AppShell from "../../components/AppShell";

const apiBase = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

type Preferences = {
  tone: string;
  formality: string;
  signature: string;
};

export default function SettingsPage() {
  const [prefs, setPrefs] = useState<Preferences>({
    tone: "Professional",
    formality: "High",
    signature: "Best regards,",
  });
  const [saved, setSaved] = useState(false);

  useEffect(() => {
    const raw = window.localStorage.getItem("prefs");
    if (!raw) return;
    try {
      const parsed = JSON.parse(raw) as Partial<Preferences>;
      setPrefs((p) => ({ ...p, ...parsed }));
    } catch {
      // ignore
    }
  }, []);

  function update<K extends keyof Preferences>(key: K, value: Preferences[K]) {
    setPrefs((p) => ({ ...p, [key]: value }));
    setSaved(false);
  }

  function save() {
    window.localStorage.setItem("prefs", JSON.stringify(prefs));
    setSaved(true);
    setTimeout(() => setSaved(false), 1500);
  }

  return (
    <AppShell>
      <div className="space-y-6">
        <div>
          <h1 className="text-3xl font-semibold">Settings</h1>
          <p className="mt-1 text-sm text-slate-300">Tùy chỉnh trải nghiệm người dùng và kiểm tra kết nối.</p>
        </div>

        <div className="rounded-2xl border border-white/10 bg-white/5 p-5">
          <div className="text-sm font-semibold">Backend API</div>
          <div className="mt-1 text-sm text-slate-300">
            Base URL: <span className="font-mono">{apiBase}</span>
          </div>
        </div>

        <div className="rounded-2xl border border-white/10 bg-white/5 p-5">
          <div className="text-sm font-semibold">Email Preferences</div>
          <div className="mt-4 grid gap-4 md:grid-cols-2">
            <div>
              <label className="text-sm text-slate-300">Tone</label>
              <input
                value={prefs.tone}
                onChange={(e) => update("tone", e.target.value)}
                className="mt-1 w-full rounded-xl border border-white/10 bg-white/5 px-3 py-2 text-sm text-slate-100"
              />
            </div>
            <div>
              <label className="text-sm text-slate-300">Formality</label>
              <input
                value={prefs.formality}
                onChange={(e) => update("formality", e.target.value)}
                className="mt-1 w-full rounded-xl border border-white/10 bg-white/5 px-3 py-2 text-sm text-slate-100"
              />
            </div>
            <div className="md:col-span-2">
              <label className="text-sm text-slate-300">Signature</label>
              <input
                value={prefs.signature}
                onChange={(e) => update("signature", e.target.value)}
                className="mt-1 w-full rounded-xl border border-white/10 bg-white/5 px-3 py-2 text-sm text-slate-100"
              />
            </div>
          </div>

          <div className="mt-4 flex items-center gap-3">
            <button onClick={save} className="rounded-xl bg-emerald-400 px-4 py-2 text-sm font-semibold text-slate-950">
              Lưu preferences
            </button>
            {saved ? <div className="text-sm text-emerald-300">Đã lưu.</div> : null}
          </div>
        </div>

        <div className="rounded-2xl border border-white/10 bg-white/5 p-5">
          <div className="text-sm font-semibold">Account</div>
          <div className="mt-1 text-sm text-slate-300">Phase sau sẽ bật Firebase Auth + FCM notifications.</div>
        </div>
      </div>
    </AppShell>
  );
}

