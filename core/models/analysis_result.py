"""
ARQUIVO: core/models/analysis_result.py
FASE 2: Modelos de dados

PAPEL: Dataclass com o resultado FINAL de uma análise (é o que a GUI exibe).

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [X] Campos: comparison, lap_time_s, ref_lap_time_s, sector_times_s, ref_sector_times_s,
  [X] corner_min_speeds_kmh, ref_corner_min_speeds_kmh, braking_points_m, line_efficiency
  [X] (tipos exatos em docs/CONTRACTS.md)

ESTRUTURA SUGERIDA:
  @dataclass class AnalysisResult

DEPENDE DE:
  - core/models/comparison_result.py

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""

from dataclasses import dataclass

from core.models.comparison_result import ComparisonResult


@dataclass
class AnalysisResult:
    comparison: ComparisonResult
    lap_time_s: float
    ref_lap_time_s: float
    sector_times_s: list[float]
    ref_sector_times_s: list[float]
    corner_min_speeds_kmh: dict[int, float]  # chave = Corner.id
    ref_corner_min_speeds_kmh: dict[int, float]
    braking_points_m: list[float]
    line_efficiency: float
