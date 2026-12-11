"""
ARQUIVO: utils/math_utils.py
FASE 1: Utilitários base

PAPEL: Funções matemáticas simples reutilizáveis.

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [ ] Divisão segura (evitar divisão por zero)
  [ ] Limitar valor entre mínimo e máximo
  [ ] Média móvel para suavizar sinais

ESTRUTURA SUGERIDA:
  def safe_divide(a: float, b: float, default: float = 0.0) -> float
  def clamp(value: float, low: float, high: float) -> float
  def moving_average(values, window: int)

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""
