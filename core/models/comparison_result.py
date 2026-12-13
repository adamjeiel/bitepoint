"""
ARQUIVO: core/models/comparison_result.py
FASE 2: Modelos de dados

PAPEL: Dataclass com o resultado da comparação volta x referência (saída do comparator).

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [ ] Campos: distance_m, user_speed_kmh, ref_speed_kmh, delta_speed_kmh, delta_time_s, pos_x,
      pos_z
  [ ] Todos np.ndarray do MESMO tamanho (um valor por ponto da grade de distância)

ESTRUTURA SUGERIDA:
  @dataclass class ComparisonResult

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""

from dataclasses import dataclass

import panda as pd


@dataclass
class ComparisonResult:
    lap_number: int
    delta_time_s: pd.Series  # delta de tempo acumulado em cada ponto
    delta_speed_kmh: pd.Series  # diferença de velocidade em cada ponto
    aligned_data: pd.DataFrame  # dados do usuário e referência alinhados
    track_key: str  # qual pista foi usada
