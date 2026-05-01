import { listItems } from "@/lib/api";

export default async function HomePage() {
  const items = await listItems();

  return (
    <main className="mx-auto min-h-screen w-full max-w-4xl px-6 py-12">
      <header className="mb-8">
        <h1 className="text-3xl font-bold">AGENDai Fullstack Base</h1>
        <p className="mt-2 text-slate-300">
          Next.js + Tailwind consumindo API FastAPI com CRUD de exemplo.
        </p>
      </header>

      <section className="rounded-xl border border-slate-700 bg-slate-900 p-6">
        <h2 className="mb-4 text-xl font-semibold">Items da API</h2>
        {items.length === 0 ? (
          <p className="text-slate-400">Nenhum item cadastrado ainda.</p>
        ) : (
          <ul className="space-y-3">
            {items.map((item) => (
              <li key={item.id} className="rounded-md border border-slate-700 p-4">
                <p className="font-medium">{item.title}</p>
                <p className="text-sm text-slate-400">{item.description ?? "Sem descricao"}</p>
              </li>
            ))}
          </ul>
        )}
      </section>
    </main>
  );
}
