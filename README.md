# API de Vendas com Flask

API REST simples em Python/Flask que expõe o faturamento de uma base de vendas.

Projeto do curso Python Impressionador (Hashtag Treinamentos), adaptado por **José Garibaldi Brilhante** a partir do notebook do curso: o código saiu do notebook e virou um `app.py` de verdade, com rotas organizadas, tratamento de erro e dados de exemplo fictícios.

## O que ela faz

- Lê uma base de vendas em CSV.
- Retorna o faturamento total e o faturamento por produto, em JSON.
- Consulta a cotação de USD, EUR e BTC em BRL numa API pública.

## Endpoints

| Rota | O que retorna |
|---|---|
| `GET /` | Faturamento total |
| `GET /health` | Status da API e nº de registros carregados |
| `GET /vendas/produtos` | Faturamento por produto |
| `GET /vendas/produtos/<produto>` | Faturamento de um produto (404 + `"Inexistente"` se não existir) |
| `GET /cambio` | Cotação USD/EUR/BTC em BRL |

## Como rodar

```bash
python -m venv .venv
source .venv/bin/activate   # no Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

A API sobe em `http://127.0.0.1:5000`.

Exemplos:

```bash
curl http://127.0.0.1:5000/
curl http://127.0.0.1:5000/vendas/produtos
curl http://127.0.0.1:5000/vendas/produtos/Camisa
curl http://127.0.0.1:5000/cambio
```

Com os dados de exemplo, o faturamento total é **R$ 2.660,00**.

## Estrutura

```
api-vendas-flask/
├── app.py               # a API Flask
├── requirements.txt     # flask, pandas, requests
├── .gitignore
├── data/
│   └── vendas_exemplo.csv   # 12 vendas fictícias, só para demonstração
└── README.md
```

## Tecnologias

Python, Flask, pandas, requests.

## Observação

Os dados em `data/vendas_exemplo.csv` são fictícios e foram criados só para demonstrar a API. A base original do curso (7.089 linhas) não foi incluída no repositório.
