"""
ARQUIVO: core/parser/validator.py
FASE 3: Parser (ler e limpar o CSV)

PAPEL: Valida se o DataFrame tem o que precisamos.

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [ ] Checar que todas as REQUIRED_COLUMNS existem (inclui pos_x e pos_z)
  [ ] Checar que as colunas são numéricas
  [ ] Checar que o DataFrame não está vazio

ESTRUTURA SUGERIDA:
  def validate(df: pd.DataFrame) -> None  # levanta ValueError se inválido

DEPENDE DE:
  - core/constants.py

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""
