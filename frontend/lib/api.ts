const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

export type Item = {
  id: number;
  title: string;
  description: string | null;
  created_at: string;
};

export async function listItems(): Promise<Item[]> {
  const response = await fetch(`${API_BASE_URL}/items`, {
    cache: "no-store"
  });
  if (!response.ok) {
    throw new Error("Falha ao listar items");
  }
  return response.json();
}
