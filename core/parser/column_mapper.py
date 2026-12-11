"""
ARQUIVO: core/parser/column_mapper.py
FASE 3: Parser (ler e limpar o CSV)

PAPEL: Padroniza nomes de colunas (cada simulador exporta de um jeito).

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [ ] Dicionário de apelidos: 'speed' -> 'speed_kmh', 'dist' -> 'distance_m', 'x' -> 'pos_x',
      'z' -> 'pos_z'...
  [ ] Renomear colunas do DataFrame

ESTRUTURA SUGERIDA:
  def map_columns(df: pd.DataFrame) -> pd.DataFrame

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""
