"""
ARQUIVO: core/metrics/braking_points.py
FASE 6: Métricas

PAPEL: Detecta os pontos de frenagem.

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [ ] Achar onde brake passa de BRAKE_THRESHOLD para cima
  [ ] Devolver a distância (m) de cada início de frenagem

ESTRUTURA SUGERIDA:
  def find_braking_points(df: pd.DataFrame, threshold: float = BRAKE_THRESHOLD) -> list[float]

DEPENDE DE:
  - core/constants.py

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""
