"""
ARQUIVO: core/parser/json_reader.py
FASE 3: Parser (ler e limpar o CSV)

PAPEL: (Opcional) Lê telemetria em formato JSON e devolve DataFrame com as mesmas colunas do
       CSV.

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [ ] Ler o JSON
  [ ] Converter para DataFrame no mesmo formato do csv_reader

ESTRUTURA SUGERIDA:
  def read_json_telemetry(path: str) -> pd.DataFrame

DEPENDE DE:
  - utils/file_utils.py

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""
