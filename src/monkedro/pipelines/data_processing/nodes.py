"""
This is a boilerplate pipeline 'data_processing'
generated using Kedro 1.9.0
"""

import pandas as pd


def clean_ventes(ventes: pd.DataFrame) -> pd.DataFrame:
    """Nettoie les ventes : noms de produits, dates, quantités manquantes."""
    ventes = ventes.copy()
    ventes["produit"] = ventes["produit"].str.strip().str.lower()
    ventes["date"] = pd.to_datetime(ventes["date"])
    ventes = ventes.dropna(subset=["quantite"])
    ventes["quantite"] = ventes["quantite"].astype(int)
    return ventes


def create_ventes_enrichies(
    ventes_clean: pd.DataFrame, produits: pd.DataFrame
) -> pd.DataFrame:
    """Ajoute les infos produit et calcule le chiffre d'affaires de chaque ligne."""
    df = ventes_clean.merge(produits, on="produit", how="left")
    df["chiffre_affaires"] = df["quantite"] * df["prix_unitaire"]
    return df
