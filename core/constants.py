"""
ARQUIVO: core/constants.py
FASE 2: Modelos de dados

PAPEL: Constantes globais (nada de 'números mágicos' espalhados pelo código).

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [ ] Listas REQUIRED_COLUMNS, OPTIONAL_COLUMNS e REFERENCE_COLUMNS (nomes exatos em
      docs/CONTRACTS.md)
  [ ] Limites e passos usados em vários arquivos (nada de número mágico solto)
  [ ] TRACKS_DIR apontando para data/tracks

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
"""
