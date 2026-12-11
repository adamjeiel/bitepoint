"""
ARQUIVO: core/parser/csv_reader.py
FASE 3: Parser (ler e limpar o CSV)

PAPEL: Lê o arquivo CSV bruto e devolve um DataFrame.

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [ ] Receber o caminho do arquivo
  [ ] Usar pandas.read_csv
  [ ] Levantar erro claro se o arquivo não abrir

ESTRUTURA SUGERIDA:
  def read_csv(path: str) -> pd.DataFrame

DEPENDE DE:
  - utils/file_utils.py

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""
