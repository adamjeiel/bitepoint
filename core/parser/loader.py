"""
ARQUIVO: core/parser/loader.py
FASE 3: Parser (ler e limpar o CSV)

PAPEL: Junta o parser inteiro: ler -> mapear -> validar -> limpar -> separar voltas.

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [ ] Chamar as funções dos outros arquivos da pasta parser na ordem certa

ESTRUTURA SUGERIDA:
  def load_laps(path: str) -> list[Lap]

DEPENDE DE:
  - csv_reader
  - column_mapper
  - validator
  - cleaner
  - lap_splitter

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""
