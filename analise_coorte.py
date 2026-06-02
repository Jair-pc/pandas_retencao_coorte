"""
Análise de Retenção por Coorte (Olist)
======================================

Calcula a matriz de retenção mês-a-mês de 4.339 clientes recorrentes do
e-commerce brasileiro Olist. "Coorte" = grupo de clientes que fizeram a
primeira compra no mesmo mês. A matriz mostra, para cada coorte, qual % voltou
a comprar nos meses seguintes.

Dataset: Brazilian E-Commerce Olist (Kaggle)
  - olist_orders_dataset.csv
  - olist_customers_dataset.csv
"""
from __future__ import annotations
import pandas as pd


def carregar(orders_csv: str, customers_csv: str) -> pd.DataFrame:
    """Lê orders + customers e devolve um DataFrame com data e cliente."""
    orders = pd.read_csv(
        orders_csv,
        usecols=["order_id", "customer_id", "order_purchase_timestamp"],
        parse_dates=["order_purchase_timestamp"],
    )
    customers = pd.read_csv(
        customers_csv,
        usecols=["customer_id", "customer_unique_id"],
    )
    df = orders.merge(customers, on="customer_id", how="left")
    df = df.rename(
        columns={
            "order_purchase_timestamp": "data",
            "customer_unique_id": "cliente",
        }
    )
    return df[["cliente", "data"]]


def filtrar_recorrentes(df: pd.DataFrame, min_compras: int = 2) -> pd.DataFrame:
    """Mantém apenas clientes com >= min_compras pedidos."""
    n_por_cliente = df.groupby("cliente")["data"].count()
    recorrentes = n_por_cliente[n_por_cliente >= min_compras].index
    return df[df["cliente"].isin(recorrentes)].copy()


def matriz_coorte(df: pd.DataFrame) -> pd.DataFrame:
    """Retorna matriz coorte_origem x periodo (meses), com % de retenção."""
    df = df.copy()
    df["mes_pedido"] = df["data"].dt.to_period("M")
    df["mes_origem"] = df.groupby("cliente")["mes_pedido"].transform("min")
    df["periodo"] = (df["mes_pedido"] - df["mes_origem"]).apply(lambda r: r.n)

    coortes = (
        df.groupby(["mes_origem", "periodo"])["cliente"]
        .nunique()
        .reset_index(name="ativos")
    )
    tamanho_coorte = coortes[coortes["periodo"] == 0][["mes_origem", "ativos"]]
    tamanho_coorte = tamanho_coorte.rename(columns={"ativos": "tamanho"})
    coortes = coortes.merge(tamanho_coorte, on="mes_origem")
    coortes["retencao_pct"] = coortes["ativos"] / coortes["tamanho"] * 100
    pivot = coortes.pivot(index="mes_origem", columns="periodo", values="retencao_pct")
    return pivot.round(1)


def main() -> None:
    df = carregar("olist_orders_dataset.csv", "olist_customers_dataset.csv")
    df = filtrar_recorrentes(df)
    print(f"Clientes recorrentes: {df['cliente'].nunique():,}".replace(",", "."))

    pivot = matriz_coorte(df)
    print("\n=== Matriz de retencao por coorte (% que voltou) ===")
    print(pivot.iloc[:8, :8].to_string())


if __name__ == "__main__":
    main()
