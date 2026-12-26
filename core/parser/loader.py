"""
ARQUIVO: core/parser/loader.py
FASE 3: Parser (ler e limpar o CSV)

PAPEL: Junta o parser inteiro: ler -> mapear -> validar -> limpar -> separar voltas.

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [ ] Chamar as funções dos outros arquivos da pasta parser na ordem certa

ESTRUTURA SUGERIDA:
  def load_laps(path: str) -> list[Lap]

DEPENDE DE:
  - csv_reader
  - column_mapper
  - validator
  - cleaner
  - lap_splitter

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""

from core.parser.cleaner import clean
from core.parser.column_mapper import map_columns
from core.parser.csv_reader import read_csv
from core.parser.json_reader import read_librecorsa_json
from core.parser.lap_splitter import split_laps
from core.parser.validator import validate
from utils.file_utils import has_extension


def load_telemetry(path: str) -> list:
    """Lê um arquivo de telemetria e devolve uma lista de voltas."""
    # 1. Detectar formato pela extensão e ler
    if has_extension(path, ".csv"):
        df = read_csv(path)
    elif has_extension(path, ".json"):
        df = read_librecorsa_json(path)
    else:
        raise ValueError(f"Formato não suportado: {path} (use .csv ou .json)")

    # 2. Padronizar nomes das colunas
    df = map_columns(df)

    # 3. Validar
    validate(df)

    # 4. Limpar
    df = clean(df)

    # 5. Separar em voltas
    return split_laps(df)
