"""
ARQUIVO: core/metrics/sector_times.py
FASE 6: Métricas

PAPEL: Calcula o tempo de cada setor.

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [ ] Dividir a pista em 3 setores (por distância)
  [ ] Somar o tempo em cada um

ESTRUTURA SUGERIDA:
  def sector_times(df: pd.DataFrame, length_m: float, n_sectors: int = NUM_SECTORS) ->
      list[float]

DEPENDE DE:
  - core/constants.py

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""
