import { useEffect, useRef, useState } from "react";
import { Icons } from "../icons";
import type { InterviewMessage } from "../types";

const initialMessages: InterviewMessage[] = [
  {
    role: "assistant",
    content:
      "Chào mừng bạn! Tôi là chuyên gia tuyển dụng từ hệ thống Emerald AI. Chúng ta sẽ bắt đầu buổi phỏng vấn thử cho vị trí Senior UI/UX Designer tại Figma. Bạn đã sẵn sàng chia sẻ về quy trình thiết kế của mình chưa?",
  },
];

export default function InterviewView() {
  const [messages, setMessages] = useState<InterviewMessage[]>(initialMessages);
  const [input, setInput] = useState("");
  const scrollRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (scrollRef.current) {
      scrollRef.current.scrollTop = scrollRef.current.scrollHeight;
    }
  }, [messages]);

  const handleSend = () => {
    if (!input.trim()) return;
    setMessages((prev) => [...prev, { role: "user", content: input }]);
    setInput("");
    setTimeout(() => {
      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content:
            "Cảm ơn bạn. Đó là một cách tiếp cận rất người dùng. Vậy bạn xử lý thế nào khi có sự xung đột giữa feedback của người dùng và định hướng business của stakeholders?",
        },
      ]);
    }, 1200);
  };

  return (
    <div className="animate-in slide-in-from-bottom-4 fade-in mx-auto flex h-[75vh] max-w-5xl flex-col duration-700">
      <div className="mb-8 flex items-center justify-between">
        <div>
          <h1 className="text-5xl font-black tracking-tight text-white">AI Interviewer</h1>
          <p className="mt-1 text-sm font-medium italic text-slate-400">Simulating Google, Meta & Figma style questions.</p>
        </div>
        <div className="flex items-center gap-4 rounded-2xl border border-white/10 bg-white/[0.04] px-5 py-2.5 backdrop-blur-xl">
          <div className="flex items-center gap-2">
            <span className="h-2 w-2 animate-pulse rounded-full bg-emerald-500" />
            <span className="text-xs font-bold uppercase tracking-widest text-emerald-400">Live Recording</span>
          </div>
          <div className="h-4 w-px bg-white/10" />
          <span className="text-xs font-bold text-slate-500">Session ID: 821-XQ</span>
        </div>
      </div>

      <div className="relative flex flex-1 flex-col overflow-hidden rounded-[3rem] border border-white/5 bg-white/[0.03] shadow-2xl backdrop-blur-xl">
        <div ref={scrollRef} className="flex-1 space-y-8 overflow-y-auto p-10 scroll-smooth">
          {messages.map((m, i) => (
            <div key={i} className={`animate-in zoom-in-95 fade-in flex duration-500 ${m.role === "user" ? "justify-end" : "justify-start"}`}>
              <div className={`group relative max-w-[75%] ${m.role === "user" ? "text-right" : "text-left"}`}>
                <div
                  className={`inline-block rounded-[2rem] px-8 py-5 text-[15px] font-medium leading-relaxed ${
                    m.role === "user"
                      ? "rounded-br-none bg-gradient-to-br from-emerald-500 to-teal-500 text-slate-950 shadow-xl shadow-emerald-500/10"
                      : "rounded-bl-none border border-white/10 bg-white/5 text-slate-200"
                  }`}
                >
                  {m.content}
                </div>
                <div className="mt-2 px-2 text-[10px] font-bold uppercase tracking-widest text-slate-600">
                  {m.role === "user" ? "Bạn · Vừa xong" : "AI Agent · Vừa xong"}
                </div>
              </div>
            </div>
          ))}
        </div>

        <div className="border-t border-white/5 bg-white/[0.01] p-8">
          <div className="group relative mx-auto max-w-3xl">
            <div className="absolute -inset-1 rounded-3xl bg-emerald-500/10 opacity-0 blur transition group-focus-within:opacity-100" />
            <input
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyDown={(e) => e.key === "Enter" && handleSend()}
              className="relative w-full rounded-2xl border border-white/10 bg-slate-950 px-6 py-5 pr-36 text-sm font-medium text-white outline-none transition-all focus:border-emerald-500/50"
              placeholder="Trả lời phỏng vấn tại đây..."
            />
            <div className="absolute bottom-2 right-2 top-2 flex gap-1.5">
              <button className="rounded-xl p-3 text-slate-500 transition hover:bg-white/5 hover:text-emerald-400">
                <Icons.Mic />
              </button>
              <button
                onClick={handleSend}
                className="rounded-xl bg-emerald-500 px-7 py-2 text-xs font-black uppercase tracking-widest text-slate-950 shadow-lg shadow-emerald-500/20 transition hover:bg-emerald-400 active:scale-95"
              >
                Gửi
              </button>
            </div>
          </div>
          <p className="mt-4 text-center text-[10px] font-bold uppercase tracking-[0.3em] text-slate-600">Press Enter to continue session</p>
        </div>
      </div>
    </div>
  );
}
