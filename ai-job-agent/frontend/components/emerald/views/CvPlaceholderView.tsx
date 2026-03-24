import type { PageId } from "../types";

type CvPlaceholderViewProps = {
  setPage: (page: PageId) => void;
};

export default function CvPlaceholderView({ setPage }: CvPlaceholderViewProps) {
  return (
    <div className="animate-in fade-in py-20 text-center duration-700">
      <h1 className="text-4xl font-black tracking-tight text-white">Tối ưu CV chuyên sâu</h1>
      <p className="mt-4 text-slate-500">Tính năng này đang được nâng cấp với thuật toán GPT-5.</p>
      <button onClick={() => setPage("landing")} className="mt-8 font-bold text-emerald-400 hover:underline">
        Quay về trang chủ
      </button>
    </div>
  );
}
