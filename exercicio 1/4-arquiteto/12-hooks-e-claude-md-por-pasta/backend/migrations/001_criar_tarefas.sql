-- Migração já aplicada em produção. Não editar.
CREATE TABLE tarefas (
    id SERIAL PRIMARY KEY,
    titulo TEXT NOT NULL,
    feita BOOLEAN NOT NULL DEFAULT FALSE
);
