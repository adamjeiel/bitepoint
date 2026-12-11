"""
ARQUIVO: utils/math_utils.py
FASE 1: Utilitários base

PAPEL: Funções matemáticas simples reutilizáveis.

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [X] Divisão segura (evitar divisão por zero)
  [X] Limitar valor entre mínimo e máximo
  [X] Média móvel para suavizar sinais

ESTRUTURA SUGERIDA:
  def safe_divide(a: float, b: float, default: float = 0.0) -> float
  def clamp(value: float, low: float, high: float) -> float
  def moving_average(values, window: int)

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""


def safe_divide(a: float, b: float, default: float = 0.0) -> float:
    """verifica se o denominador é 0 e só depois executa"""
    if b == 0:
        return default
    return a / b


def clamp(value: float, low: float = 0.0, high: float = 1.0) -> float:
    """se receber um valor fora dos limites formata pra dentro (entre 0 e 1)"""
    if value > high:
        return high
    elif value < low:
        return low
    return value


def moving_average(values: list[float], window: int) -> list[float]:
    """Calcula a média móvel de uma lista de valores com uma janela de tamanho `window`."""
    resultado = []

    for i in range(len(values) - window + 1):
        pedaco = values[i : i + window]
        media = sum(pedaco) / len(pedaco)
        resultado.append(media)

    return resultado
