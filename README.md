# Análise de Retenção por Coorte (Olist)

Análise de **4.339 clientes recorrentes** do e-commerce brasileiro Olist (Kaggle), respondendo: *quem volta a comprar, e quando?*. Construo a matriz coorte clássica (mês de origem × meses depois) para revelar o ritmo de retenção mês a mês — e quais grupos têm mais valor no tempo.

---

## Objetivo

Retenção é o KPI mais traiçoeiro do e-commerce: é fácil ficar fascinado pelo crescimento de novos clientes e não perceber que **a base antiga está sumindo**. A análise de coorte separa isso: mostra, para cada grupo de "primeira compra", quantos voltaram nos meses seguintes.

A pergunta que essa análise responde:
> *"Dos clientes que fizeram a primeira compra em janeiro, quantos % voltaram em fevereiro? em março? em junho?"*

A resposta orienta decisões reais — campanhas de re-engajamento, definição de "cliente ativo", estratégia de CRM.

---

## Dataset

- **Fonte:** [Brazilian E-Commerce Public Dataset by Olist (Kaggle)](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)
- **Arquivos usados:**
  - `olist_orders_dataset.csv` — pedidos
  - `olist_customers_dataset.csv` — clientes
- **Período:** 2016 - 2018
- **Filtro:** clientes com 2+ pedidos (recorrentes) → ~4.339 clientes

---

## Conceitos-chave

| Termo | Significado |
|---|---|
| **Coorte** | Grupo de clientes que fez a primeira compra no mesmo mês |
| **Mês de origem** | O mês da primeira compra (define a coorte) |
| **Período** | Distância em meses entre a primeira compra e a compra observada |
| **Retenção (%)** | % da coorte que ainda compra naquele período |

---

## Stack

| Camada | Tecnologia |
|--------|-----------|
| Linguagem | Python 3.11+ |
| Análise | Pandas |
| Visualização (no portfólio) | Matplotlib (heatmap Dark Terminal) |

---

## Como rodar

```bash
git clone https://github.com/Jair-pc/pandas_retencao_coorte.git
cd pandas_retencao_coorte

# baixe os CSVs do Olist no Kaggle e coloque na raiz
# https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

pip install pandas
python analise_coorte.py
```

---

## Resultados

- **Total de clientes recorrentes:** ~4.339
- **Matriz mostra:** queda esperada de retenção mês a mês (cauda longa, padrão de e-commerce)
- **Insight:** coortes podem ter padrões muito diferentes — uma coorte que entrou em campanha promocional retém menos que coorte orgânica

> A visualização (heatmap) deixa óbvio quais coortes "morreram cedo" e quais resistem.

---

## Estrutura

```
.
├── analise_coorte.py       # cálculo da matriz coorte
├── README.md               # este arquivo
└── (olist_*.csv)           # datasets — baixar do Kaggle separadamente
```

---

## O que esse projeto demonstra

- **Pandas avançado:** `groupby.transform`, `Period` arithmetic, `pivot`
- Construção da clássica **matriz de coorte** sem pacote externo
- Filtro de "clientes recorrentes" usando `groupby + count`
- Trabalho com dados reais (Olist) em vez de exemplo sintético

---

## Autor

**Jair Pereira da Silva Júnior** — Analista de Dados
GitHub: [@Jair-pc](https://github.com/Jair-pc) · [Portfólio](https://github.com/Jair-pc/portfolio_site)
