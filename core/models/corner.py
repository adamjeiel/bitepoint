"""
ARQUIVO: core/models/corner.py
FASE 2: Modelos de dados

PAPEL: Dataclass que representa UMA curva da pista.

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [X] Campos: id (int), name (str), distance_m (float)

ESTRUTURA SUGERIDA:
  @dataclass class Corner

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""

from dataclasses import dataclass


@dataclass
class Corner:
    id: int
    name: str
    distance_m: float
