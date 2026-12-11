"""
ARQUIVO: core/resampler.py
FASE 4: Reamostragem e referência (volta ideal)

PAPEL: Reamostra uma volta numa grade de distância fixa (interpolação linear). Usado pela
       REFERÊNCIA e pelo COMPARADOR.

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [ ] Criar grade de 0 até max(distance_m) com passo RESAMPLE_STEP_M
  [ ] numpy.interp em cada coluna numérica
  [ ] Devolver DataFrame com distance_m como primeira coluna

ESTRUTURA SUGERIDA:
  def resample_by_distance(df: pd.DataFrame, step_m: float = RESAMPLE_STEP_M) -> pd.DataFrame

DEPENDE DE:
  - core/constants.py

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""
