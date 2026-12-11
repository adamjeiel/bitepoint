"""
ARQUIVO: gui/workers/analysis_worker.py
FASE 8: GUI - juntar tudo e rodar

PAPEL: Roda a análise numa thread separada para a janela não travar.

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [ ] QThread com sinais result_ready(AnalysisResult) e failed(str)  # NÃO use o nome
      'finished': já existe no QThread
  [ ] Receber caminho do arquivo, número da volta e chave da pista
  [ ] load_laps -> load_track -> compare -> build_summary

ESTRUTURA SUGERIDA:
  class AnalysisWorker(QThread)

DEPENDE DE:
  - core/parser/loader.py
  - core/reference/track_loader.py
  - core/comparator/comparator.py
  - core/metrics/summary.py

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""
