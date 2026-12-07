from flask import Flask, jsonify

from .clientes import buscar_cliente

app = Flask(__name__)


@app.get("/clientes/<int:cid>")
def cliente(cid: int):
    return jsonify(buscar_cliente(cid).model_dump())
