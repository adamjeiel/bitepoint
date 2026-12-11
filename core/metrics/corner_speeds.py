"""
ARQUIVO: core/metrics/corner_speeds.py
FASE 6: Métricas

PAPEL: Velocidade mínima em cada curva.

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [ ] Para cada Corner, olhar uma janela ao redor da distância
  [ ] Pegar o mínimo de speed_kmh

ESTRUTURA SUGERIDA:
  def min_speed_per_corner(df: pd.DataFrame, corners: list[Corner], window_m: float =
      CORNER_WINDOW_M) -> dict[int, float]  # chave = corner.id

DEPENDE DE:
  - core/models/corner.py
  - core/constants.py

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""
