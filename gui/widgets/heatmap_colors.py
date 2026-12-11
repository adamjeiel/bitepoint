"""
ARQUIVO: gui/widgets/heatmap_colors.py
FASE 7: GUI - peças pequenas (widgets)

PAPEL: Converte delta (ganho/perda) em cor.

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [ ] Entrada: delta_speed_kmh. Positivo (usuário mais rápido) = verde, negativo = vermelho
  [ ] Normalizar os valores para 0..1

ESTRUTURA SUGERIDA:
  def delta_to_colors(delta: np.ndarray) -> np.ndarray

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""
