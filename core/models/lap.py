"""
ARQUIVO: core/models/lap.py
FASE 2: Modelos de dados

PAPEL: Dataclass que representa UMA volta do usuário.

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [ ] Campos: number (int), lap_time_s (float), data (DataFrame com as colunas do CSV)

ESTRUTURA SUGERIDA:
  @dataclass class Lap

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""

from dataclasses import dataclass

import pandas as pd


@dataclass
class Lap:
    number: int
    lap_time_s: float
    data: pd.DataFrame
