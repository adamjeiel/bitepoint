"""
ARQUIVO: core/parser/csv_reader.py
FASE 3: Parser (ler e limpar o CSV)

PAPEL: Lê o arquivo CSV bruto e devolve um DataFrame.

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [ ] Receber o caminho do arquivo
  [ ] Usar pandas.read_csv
  [ ] Levantar erro claro se o arquivo não abrir

ESTRUTURA SUGERIDA:
  def read_csv(path: str) -> pd.DataFrame

DEPENDE DE:
  - utils/file_utils.py

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""

import pandas as pd

from utils.file_utils import has_extension


def read_csv(path: str) -> pd.DataFrame:
    """Lê um CSV de telemetria e devolve o DataFrame bruto."""
    if not has_extension(path, ".csv"):
        raise ValueError(f"O arquivo {path} precisa ter a extensão .csv")
    try:
        return pd.read_csv(path)
    except FileNotFoundError as error:
        raise FileNotFoundError(f"Arquivo {path} não encontrado") from error
    except pd.errors.EmptyDataError as error:
        raise ValueError(f"Arquivo {path} está vazio") from error
    except pd.errors.ParserError as error:
        raise ValueError(f"Arquivo {path} está mal formatado") from error
