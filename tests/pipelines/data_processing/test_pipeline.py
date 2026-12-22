"""
This is a boilerplate test file for pipeline 'data_processing'
generated using Kedro 1.9.0.
Please add your pipeline tests here.

Kedro recommends using `pytest` framework, more info about it can be found
in the official documentation:
https://docs.pytest.org/en/latest/getting-started.html
"""

import pandas as pd
import pytest

from monkedro.pipelines.data_processing.nodes import (
    clean_ventes,
    create_ventes_enrichies,
)


@pytest.fixture
def ventes():
    """Ventes brutes : noms hétérogènes, dates en texte, une quantité manquante."""
    return pd.DataFrame(
        {
            "date": ["2026-01-01", "2026-01-02", "2026-01-03", "2026-01-04"],
            "produit": [" Tarte ", "COOKIE", "tarte", "Pain de Mie"],
            "quantite": [2.0, None, 5.0, 3.0],
        }
    )


@pytest.fixture
def ventes_clean():
    return pd.DataFrame(
        {
            "date": pd.to_datetime(["2026-01-01", "2026-01-02", "2026-01-03"]),
            "produit": ["tarte", "cookie", "tarte"],
            "quantite": [2, 3, 5],
        }
    )


@pytest.fixture
def produits():
    return pd.DataFrame(
        {
            "produit": ["cookie", "tarte"],
            "categorie": ["biscuit", "patisserie"],
            "prix_unitaire": [1.5, 4.0],
        }
    )


class TestCleanVentes:
    def test_supprime_les_quantites_manquantes(self, ventes):
        result = clean_ventes(ventes)

        assert result["quantite"].tolist() == [2, 5, 3]

    def test_normalise_les_noms_de_produits(self, ventes):
        result = clean_ventes(ventes)

        assert result["produit"].tolist() == ["tarte", "tarte", "pain de mie"]

    def test_convertit_les_dates(self, ventes):
        result = clean_ventes(ventes)

        assert pd.api.types.is_datetime64_any_dtype(result["date"])
        assert result["date"].tolist() == [
            pd.Timestamp("2026-01-01"),
            pd.Timestamp("2026-01-03"),
            pd.Timestamp("2026-01-04"),
        ]

    def test_convertit_les_quantites_en_entiers(self, ventes):
        result = clean_ventes(ventes)

        assert pd.api.types.is_integer_dtype(result["quantite"])

    def test_ne_modifie_pas_les_donnees_d_entree(self, ventes):
        original = ventes.copy()

        clean_ventes(ventes)

        pd.testing.assert_frame_equal(ventes, original)


class TestCreateVentesEnrichies:
    def test_ajoute_les_infos_produit(self, ventes_clean, produits):
        result = create_ventes_enrichies(ventes_clean, produits)

        assert result["categorie"].tolist() == ["patisserie", "biscuit", "patisserie"]
        assert result["prix_unitaire"].tolist() == [4.0, 1.5, 4.0]

    def test_calcule_le_chiffre_d_affaires(self, ventes_clean, produits):
        result = create_ventes_enrichies(ventes_clean, produits)

        assert result["chiffre_affaires"].tolist() == [8.0, 4.5, 20.0]

    def test_conserve_les_ventes_de_produits_inconnus(self, ventes_clean, produits):
        sans_cookie = produits[produits["produit"] != "cookie"]

        result = create_ventes_enrichies(ventes_clean, sans_cookie)

        assert result["produit"].tolist() == ["tarte", "cookie", "tarte"]
        assert result["chiffre_affaires"].isna().tolist() == [False, True, False]
