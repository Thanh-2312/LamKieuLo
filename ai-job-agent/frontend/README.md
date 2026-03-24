# Frontend Guide (Dễ nhìn - dễ chạy)

## Cấu trúc chính
- `app/` các trang theo route
  - `page.tsx` dashboard
  - `jobs/page.tsx`
  - `cv-optimizer/page.tsx`
  - `interview/page.tsx`
  - `settings/page.tsx`
- `components/layout/` layout dùng chung
  - `AppShell.tsx`
- `components/AppShell.tsx` file tương thích import cũ (re-export)
- `lib/` logic gọi API và Firebase
  - `api.ts`
  - `firebase.ts`
- `app/globals.css` style global
- `tailwind.config.ts` + `postcss.config.mjs` cấu hình CSS

## Chạy local
```bash
cd /c/Documents/Google/ai-job-agent/frontend
npm install
npm run dev
```

Mở `http://localhost:3000`

## Kết nối backend
Tạo `frontend/.env.local`:
```env
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
```

