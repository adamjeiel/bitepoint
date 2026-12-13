"""
ARQUIVO: core/constants.py
FASE 2: Modelos de dados

PAPEL: Constantes globais (nada de 'números mágicos' espalhados pelo código).

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [X] Listas REQUIRED_COLUMNS, OPTIONAL_COLUMNS e REFERENCE_COLUMNS (nomes exatos em
      docs/CONTRACTS.md)
  [X] Limites e passos usados em vários arquivos (nada de número mágico solto)
  [X] TRACKS_DIR apontando para data/tracks

ESTRUTURA SUGERIDA:
  REQUIRED_COLUMNS: list[str]
  OPTIONAL_COLUMNS: list[str]
  REFERENCE_COLUMNS: list[str]
  TOP_PERCENT: float = 0.10
  RESAMPLE_STEP_M: float = 1.0
  NUM_SECTORS: int = 3
  MIN_LAP_POINTS: int = 10
  CORNER_WINDOW_M: float = 50.0
  BRAKE_THRESHOLD: float = 0.1
  TRACKS_DIR: Path

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.

Constantes globais do projeto.
Valores de ajuste (BRAKE_THRESHOLD, CORNER_WINDOW_M) são chutes iniciais
e podem ser refinados com dados reais.

Constantes globais do projeto.
Valores de ajuste (BRAKE_THRESHOLD, CORNER_WINDOW_M) são chutes iniciais
e podem ser refinados com dados reais.
"""

from pathlib import Path

# Colunas do CSV de telemetria (CONTRACTS.md seção 3)
REQUIRED_COLUMNS: list[str] = [
    "timestamp",
    "distance_m",
    "speed_kmh",
    "throttle",
    "brake",
    "pos_x",
    "pos_z",
]

OPTIONAL_COLUMNS: list[str] = [
    "accel_x",
]

REFERENCE_COLUMNS: list[str] = [
    "distance_m",
    "speed_kmh",
    "pos_x",
    "pos_z",
]

# Seleção de voltas de referência
TOP_PERCENT: float = 0.10  # Top 10% das melhores voltas

# Reamostragem
RESAMPLE_STEP_M: float = 1.0  # Distância entre pontos reamostrados (metros)

# Setores
NUM_SECTORS: int = 3  # Número de setores da pista

# Validação de voltas
MIN_LAP_POINTS: int = 10  # Mínimo de pontos pra uma volta ser válida

# Curvas
CORNER_WINDOW_M: float = 50.0  # Janela em metros pra achar velocidade mínima na curva

# Frenagem
BRAKE_THRESHOLD: float = 0.1  # Limiar de freio (0.0 a 1.0) pra detectar frenagem

# Caminho das pistas
TRACKS_DIR: Path = Path("data/tracks")
