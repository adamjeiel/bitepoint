"""
ARQUIVO: core/reference/reference_median.py
FASE 4: Reamostragem e referência (volta ideal)

PAPEL: Calcula a volta de referência = mediana ponto a ponto das melhores voltas. Usado só por
       tools/build_reference.py.

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [ ] Reamostrar cada volta com core/resampler.py
  [ ] Mediana ponto a ponto de speed_kmh, pos_x e pos_z

ESTRUTURA SUGERIDA:
  def build_reference(laps: list[Lap]) -> pd.DataFrame  # colunas = REFERENCE_COLUMNS

DEPENDE DE:
  - core/resampler.py
  - core/constants.py

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""
