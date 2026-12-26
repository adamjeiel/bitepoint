"""
ARQUIVO: core/parser/validator.py
FASE 3: Parser (ler e limpar o CSV)

PAPEL: Valida se o DataFrame tem o que precisamos.

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [ ] Checar que todas as REQUIRED_COLUMNS existem (inclui pos_x e pos_z)
  [ ] Checar que as colunas são numéricas
  [ ] Checar que o DataFrame não está vazio

ESTRUTURA SUGERIDA:
  def validate(df: pd.DataFrame) -> None  # levanta ValueError se inválido

DEPENDE DE:
  - core/constants.py

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""

import pandas as pd

from core.constants import REQUIRED_COLUMNS


def validate(df: pd.DataFrame) -> None:
    """Confere se o DataFrame tem dados, as colunas obrigatórias e se elas são numéricas."""
    if df.empty:
        raise ValueError("O arquivo não tem dados")
    try:
        df[REQUIRED_COLUMNS]
    except KeyError as error:
        raise ValueError("Faltam colunas obrigatórias") from error
    for column in REQUIRED_COLUMNS:
        if not pd.api.types.is_numeric_dtype(df[column]):
            raise ValueError(f"A coluna {column} precisa ser numérica")
