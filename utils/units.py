"""
ARQUIVO: utils/units.py
FASE 1: Utilitários base

PAPEL: Conversões de unidade e formatação de tempo.

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [X] Converter km/h <-> m/s
  [X] Formatar segundos como 'M:SS.mmm' (ex: 1:58.432)

ESTRUTURA SUGERIDA:
  def kmh_to_ms(v: float) -> float
  def ms_to_kmh(v: float) -> float
  def format_laptime(seconds: float) -> str

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""


def kmh_to_ms(v: float) -> float:
    """Converte kmh para metro por segundo"""
    v = v / 3.6
    return v


def ms_to_kmh(v: float) -> float:
    """Converte metro por segundo para kmh"""
    v = v * 3.6
    return v


def format_laptime(seconds: float) -> str:
    """Formata segundos brutos em MM:SS:MSMS"""
    minutes = int(seconds / 60)
    rest_seconds = int(seconds % 60)
    mili_seconds = int((seconds % 1) * 1000)
    return f"{minutes}:{rest_seconds:02d}.{mili_seconds:03d}"
