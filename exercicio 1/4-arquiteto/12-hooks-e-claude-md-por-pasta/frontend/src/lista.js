export async function carregarTarefas(baseUrl) {
  const resp = await fetch(`${baseUrl}/tarefas`);
  if (!resp.ok) throw new Error("Falha ao carregar tarefas");
  return resp.json();
}

export function renderizar(tarefas, container) {
  container.innerHTML = tarefas
    .map((t) => `<li class="${t.feita ? "feita" : ""}">${t.titulo}</li>`)
    .join("");
}
