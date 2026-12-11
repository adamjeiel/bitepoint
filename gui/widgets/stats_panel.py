"""
ARQUIVO: gui/widgets/stats_panel.py
FASE 7: GUI - peças pequenas (widgets)

PAPEL: Painel com vários StatCards (tempo, setores, eficiência).

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [ ] Criar os cards
  [ ] Método para preencher com AnalysisResult

ESTRUTURA SUGERIDA:
  class StatsPanel(QWidget)
  def update_data(self, result: AnalysisResult) -> None

DEPENDE DE:
  - stat_card.py

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""
