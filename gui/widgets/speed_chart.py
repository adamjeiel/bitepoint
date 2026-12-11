"""
ARQUIVO: gui/widgets/speed_chart.py
FASE 7: GUI - peças pequenas (widgets)

PAPEL: Gráfico de velocidade: usuário x referência sobrepostos.

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [ ] Duas linhas vs distância
  [ ] Legenda e eixos rotulados

ESTRUTURA SUGERIDA:
  class SpeedChart(MplCanvas)
  def update_data(self, comparison: ComparisonResult) -> None

DEPENDE DE:
  - mpl_canvas.py

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""
