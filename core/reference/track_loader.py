"""
ARQUIVO: core/reference/track_loader.py
FASE 4: Reamostragem e referência (volta ideal)

PAPEL: Carrega o JSON de uma pista e devolve um objeto Track.

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [ ] list_tracks(): nomes dos .json em TRACKS_DIR (sem extensão)
  [ ] load_track(key): ler o JSON e montar Track, Corners e reference (DataFrame)
  [ ] Validar que reference tem as REFERENCE_COLUMNS

ESTRUTURA SUGERIDA:
  def list_tracks() -> list[str]
  def load_track(name: str) -> Track

DEPENDE DE:
  - core/models/track.py
  - core/models/corner.py
  - core/constants.py
  - utils/file_utils.py

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""
