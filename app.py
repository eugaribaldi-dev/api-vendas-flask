"""API de vendas com Flask.

Projeto do curso Python Impressionador (Hashtag Treinamentos),
adaptado por José Garibaldi Brilhante.

O que faz:
- Lê uma base de vendas (CSV de exemplo, com dados fictícios).
- Expõe o faturamento total e o faturamento por produto em JSON.

Como rodar:
    python -m venv .venv
    source .venv/bin/activate   # no Windows: .venv\\Scripts\\activate
    pip install -r requirements.txt
    python app.py

A API sobe em http://127.0.0.1:5000
"""

import os
from pathlib import Path

import pandas as pd
import requests
from flask import Flask, jsonify

BASE_DIR = Path(__file__).resolve().parent
DADOS = BASE_DIR / "data" / "vendas_exemplo.csv"

app = Flask(__name__)


def carregar_vendas() -> pd.DataFrame:
    """Carrega a base de vendas. Levanta erro claro se o arquivo faltar."""
    if not DADOS.exists():
        raise FileNotFoundError(
            f"Base de vendas não encontrada: {DADOS}. "
            "Confira se o arquivo data/vendas_exemplo.csv existe."
        )
    return pd.read_csv(DADOS)


# Carrega uma vez na inicialização; a base de exemplo é pequena.
TABELA = carregar_vendas()


def faturamento_por_produto() -> pd.DataFrame:
    """Agrupa o valor final por produto."""
    return TABELA[["Produto", "Valor Final"]].groupby("Produto").sum()


@app.route("/")
def faturamento_total():
    """Faturamento total de todas as vendas."""
    faturamento = float(TABELA["Valor Final"].sum())
    return jsonify({"faturamento": round(faturamento, 2)})


@app.route("/health")
def saude():
    """Rota simples para checar se a API está no ar."""
    return jsonify({"status": "ok", "registros": len(TABELA)})


@app.route("/vendas/produtos")
def vendas_produtos():
    """Faturamento total por produto."""
    agrupado = faturamento_por_produto()
    return jsonify(agrupado["Valor Final"].to_dict())


@app.route("/vendas/produtos/<produto>")
def faturamento_produto(produto):
    """Faturamento de um produto específico.

    Exemplo: /vendas/produtos/Camisa
    Retorna {"Camisa": "Inexistente"} quando o produto não existe.
    """
    agrupado = faturamento_por_produto()
    if produto in agrupado.index:
        valor = float(agrupado.loc[produto, "Valor Final"])
        return jsonify({produto: round(valor, 2)})
    return jsonify({produto: "Inexistente"}), 404


@app.route("/cambio")
def cambio():
    """Cotação atual de USD, EUR e BTC em BRL (API pública AwesomeAPI).

    Se a API externa estiver fora do ar, retorna erro 502 com mensagem.
    """
    url = "https://economia.awesomeapi.com.br/last/USD-BRL,EUR-BRL,BTC-BRL"
    try:
        resposta = requests.get(url, timeout=5)
        resposta.raise_for_status()
    except requests.RequestException as exc:
        return jsonify({"erro": "Não foi possível consultar a cotação.", "detalhe": str(exc)}), 502
    return jsonify(resposta.json())


if __name__ == "__main__":
    porta = int(os.environ.get("PORT", "5000"))
    app.run(host="127.0.0.1", port=porta, debug=False)
