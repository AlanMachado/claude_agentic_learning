from flask import Flask, jsonify, request

app = Flask(__name__)
TAREFAS: list[dict] = []


@app.get("/tarefas")
def listar():
    return jsonify(TAREFAS)


@app.post("/tarefas")
def criar():
    dados = request.get_json()
    tarefa = {"id": len(TAREFAS) + 1, "titulo": dados["titulo"], "feita": False}
    TAREFAS.append(tarefa)
    return jsonify(tarefa), 201
