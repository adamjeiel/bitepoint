"""
ARQUIVO: core/comparator/aligner.py
FASE 5: Comparador (alinhar e calcular deltas)

PAPEL: Alinha volta do usuário e referência na mesma grade.

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [ ] Reamostrar as duas voltas com resample_by_distance
  [ ] Cortar as duas para o menor comprimento comum
  [ ] Garantir mesmas linhas de distance_m nas duas saídas

ESTRUTURA SUGERIDA:
  def align(user: pd.DataFrame, ref: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]

DEPENDE DE:
  - core/resampler.py

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""
