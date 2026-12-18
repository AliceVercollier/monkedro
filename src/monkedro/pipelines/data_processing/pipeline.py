"""
This is a boilerplate pipeline 'data_processing'
generated using Kedro 1.9.0
"""

from kedro.pipeline import Node, Pipeline  # noqa

from .nodes import clean_ventes, create_ventes_enrichies


def create_pipeline(**kwargs) -> Pipeline:
    return Pipeline(
        [
            Node(
                name="clean_ventes",
                func=clean_ventes,
                inputs=["ventes"],
                outputs="ventes_clean",
            ),
            Node(
                name="create_ventes_enrichies",
                func=create_ventes_enrichies,
                inputs=["ventes_clean", "produits"],
                outputs="ventes_enrichies",
            ),
        ]
    )
