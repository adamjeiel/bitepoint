"""
ARQUIVO: core/parser/lap_splitter.py
FASE 3: Parser (ler e limpar o CSV)

PAPEL: Separa várias voltas que vêm no mesmo arquivo.

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [ ] Detectar nova volta quando distance_m diminui
  [ ] Zerar o timestamp no início de cada volta
  [ ] Calcular lap_time_s (último timestamp - primeiro)
  [ ] Descartar voltas com menos de MIN_LAP_POINTS pontos
  [ ] Devolver list[Lap] com distance_m crescente dentro de cada volta

ESTRUTURA SUGERIDA:
  def split_laps(df: pd.DataFrame) -> list[Lap]

DEPENDE DE:
  - core/models/lap.py
  - core/constants.py

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""
