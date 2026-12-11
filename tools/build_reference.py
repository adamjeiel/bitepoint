"""
ARQUIVO: tools/build_reference.py
FASE 4: Reamostragem e referência (volta ideal)

PAPEL: Script de linha de comando que GERA o JSON de uma pista a partir de vários CSVs (roda 1x,
       fora do app).

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [ ] Receber pasta de CSVs e a chave da pista (argparse)
  [ ] load_laps de cada CSV
  [ ] select_top_laps -> build_reference
  [ ] Gravar em data/tracks/<pista>.json mantendo length_m e corners

ESTRUTURA SUGERIDA:
  def main() -> None

DEPENDE DE:
  - core/parser/loader.py
  - core/reference/reference_selector.py
  - core/reference/reference_median.py
  - utils/file_utils.py

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""
