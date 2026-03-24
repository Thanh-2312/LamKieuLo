const baseUrl = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

async function handleJsonResponse<T>(res: Response): Promise<T> {
  const text = await res.text();
  if (!text) return {} as T;
  try {
    return JSON.parse(text) as T;
  } catch {
    throw new Error(`Phản hồi không phải JSON: ${text.slice(0, 200)}`);
  }
}

export async function apiGet<T>(path: string): Promise<T> {
  const res = await fetch(`${baseUrl}${path}`, { cache: "no-store" });
  if (!res.ok) throw new Error(`GET ${path} thất bại (${res.status})`);
  return handleJsonResponse<T>(res);
}

export async function apiPostJson<TReq, TRes>(path: string, body: TReq): Promise<TRes> {
  const res = await fetch(`${baseUrl}${path}`, {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify(body),
  });
  if (!res.ok) throw new Error(`POST ${path} thất bại (${res.status})`);
  return handleJsonResponse<TRes>(res);
}

