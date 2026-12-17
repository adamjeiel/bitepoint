"""
ARQUIVO: core/models/track.py
FASE 2: Modelos de dados

PAPEL: Dataclass que representa uma PISTA (nome, comprimento, curvas, volta ideal).

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [ ] Campos: key, name, length_m, corners (list[Corner]), reference (DataFrame)

ESTRUTURA SUGERIDA:
  @dataclass class Track

DEPENDE DE:
  - core/models/corner.py

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""

from dataclasses import dataclass

import pandas as pd

from core.models.corner import Corner


@dataclass
class Track:
    key: str
    name: str
    lenght_m: int
    corners: list[Corner]
    reference: pd.DataFrame
