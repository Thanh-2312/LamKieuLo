"use client";

import { useEffect, useMemo, useRef, useState } from "react";
import AppShell from "../../components/AppShell";

const apiBase = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

type ChatMessage = { role: "user" | "assistant" | "system"; content: string };

function toWsUrl(httpBase: string) {
  if (httpBase.startsWith("https://")) return httpBase.replace("https://", "wss://");
  if (httpBase.startsWith("http://")) return httpBase.replace("http://", "ws://");
  return httpBase;
}

export default function InterviewPage() {
  const [userId] = useState<string>("demo-user");
  const [jobId, setJobId] = useState<string>("mock-job-1");
  const [wsStatus, setWsStatus] = useState<string>("Chưa kết nối");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [messages, setMessages] = useState<ChatMessage[]>([
    { role: "system", content: "Bắt đầu phiên luyện phỏng vấn để nhận câu hỏi từ AI." },
  ]);
  const [input, setInput] = useState<string>("");
  const wsRef = useRef<WebSocket | null>(null);

  const wsUrl = useMemo(() => `${toWsUrl(apiBase)}/api/workflows/interview/ws`, []);

  useEffect(() => {
    return () => {
      wsRef.current?.close();
    };
  }, []);

  async function startSession() {
    setLoading(true);
    setError(null);
    try {
      const ws = new WebSocket(wsUrl);
      wsRef.current = ws;

      ws.onopen = () => {
        setWsStatus("Đã kết nối");
        ws.send(JSON.stringify({ user_id: userId, job_id: jobId }));
        setMessages((prev) => [...prev, { role: "assistant", content: "Đang khởi tạo phiên..." }]);
      };

      ws.onmessage = (event) => {
        try {
          const data = JSON.parse(event.data);
          if (typeof data?.status === "string") {
            if (data.status === "not_implemented") {
              setWsStatus("Đã nhận trạng thái not_implemented");
              setMessages((prev) => [
                ...prev,
                { role: "assistant", content: data.detail ?? "Workflow chưa triển khai ở Phase 1" },
              ]);
              return;
            }
            setMessages((prev) => [...prev, { role: "assistant", content: JSON.stringify(data) }]);
            return;
          }
          setMessages((prev) => [...prev, { role: "assistant", content: event.data }]);
        } catch {
          setMessages((prev) => [...prev, { role: "assistant", content: event.data }]);
        }
      };

      ws.onclose = () => setWsStatus("Kết nối đã đóng");
      ws.onerror = () => setError("WebSocket gặp lỗi");
    } finally {
      setLoading(false);
    }
  }

  function sendAnswer() {
    const ws = wsRef.current;
    if (!ws || ws.readyState !== WebSocket.OPEN) return;
    if (!input.trim()) return;

    const content = input.trim();
    setInput("");
    setMessages((prev) => [...prev, { role: "user", content }]);

    ws.send(JSON.stringify({ role: "user", content }));
  }

  return (
    <AppShell>
      <div className="space-y-6">
        <div>
          <h1 className="text-3xl font-semibold">Interview Practice</h1>
          <p className="mt-1 text-sm text-slate-300">Màn hình luyện phỏng vấn dạng chat để demo trải nghiệm end-to-end.</p>
        </div>

        {error ? <div className="rounded-xl border border-rose-400/30 bg-rose-400/10 p-3 text-sm text-rose-300">{error}</div> : null}

        <div className="rounded-2xl border border-white/10 bg-white/5 p-4">
          <div className="flex flex-col gap-3 md:flex-row md:items-end md:justify-between">
            <div className="flex flex-col gap-2 md:w-72">
              <label className="text-sm text-slate-300">Job ID</label>
              <input
                value={jobId}
                onChange={(e) => setJobId(e.target.value)}
                className="rounded-xl border border-white/10 bg-white/5 px-3 py-2 text-sm text-slate-100"
              />
            </div>
            <button
              onClick={startSession}
              disabled={loading}
              className="h-10 rounded-xl bg-violet-400 px-4 text-sm font-semibold text-slate-950 disabled:opacity-60"
            >
              {loading ? "Đang khởi tạo..." : "Start session"}
            </button>
            <div className="text-sm text-slate-300">{wsStatus}</div>
          </div>
        </div>

        <div className="rounded-2xl border border-white/10 bg-white/5 p-4">
          <div className="h-80 overflow-auto rounded-xl border border-white/10 bg-slate-900 p-3">
            {messages.map((m, idx) => (
              <div key={`${idx}-${m.role}`} className="mb-2">
                <div className="text-xs font-semibold uppercase tracking-wide text-slate-400">{m.role}</div>
                <div className="whitespace-pre-wrap text-sm text-slate-100">{m.content}</div>
              </div>
            ))}
          </div>

          <div className="mt-3 flex gap-2">
            <input
              value={input}
              onChange={(e) => setInput(e.target.value)}
              className="flex-1 rounded-xl border border-white/10 bg-white/5 px-3 py-2 text-sm text-slate-100"
              placeholder="Nhập câu trả lời..."
              onKeyDown={(e) => {
                if (e.key === "Enter") sendAnswer();
              }}
            />
            <button
              onClick={sendAnswer}
              className="rounded-xl bg-emerald-400 px-4 py-2 text-sm font-semibold text-slate-950"
            >
              Gửi
            </button>
          </div>
        </div>
      </div>
    </AppShell>
  );
}

