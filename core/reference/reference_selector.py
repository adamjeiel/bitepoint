"""
ARQUIVO: core/reference/reference_selector.py
FASE 4: Reamostragem e referência (volta ideal)

PAPEL: Escolhe as melhores voltas (top 10%). Usado só pela ferramenta tools/build_reference.py.

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [ ] Ordenar voltas por tempo
  [ ] Pegar a fatia TOP_PERCENT (mínimo 1 volta)

ESTRUTURA SUGERIDA:
  def select_top_laps(laps: list[Lap]) -> list[Lap]

DEPENDE DE:
  - core/constants.py

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""
