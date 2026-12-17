"""
ARQUIVO: core/models/comparison_result.py
FASE 2: Modelos de dados

PAPEL: Dataclass com o resultado da comparação volta x referência (saída do comparator).

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [X] Campos: distance_m, user_speed_kmh, ref_speed_kmh, delta_speed_kmh, delta_time_s, pos_x,
      pos_z
  [X] Todos np.ndarray do MESMO tamanho (um valor por ponto da grade de distância)

ESTRUTURA SUGERIDA:
  @dataclass class ComparisonResult

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""

from dataclasses import dataclass

import numpy as np


@dataclass
class ComparisonResult:  # todos np.ndarray do mesmo tamanho
    distance_m: np.ndarray
    user_speed_kmh: np.ndarray
    ref_speed_kmh: np.ndarray
    delta_speed_kmh: np.ndarray  # usuário - referência
    delta_time_s: np.ndarray  # acumulado, usuário - referência
    pos_x: np.ndarray  # traçado da REFERÊNCIA
    pos_z: np.ndarray
