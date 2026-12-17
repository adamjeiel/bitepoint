"""
ARQUIVO: core/parser/json_reader.py
FASE 3: Parser (ler e limpar o CSV)

PAPEL: (Opcional) Lê telemetria em formato JSON e devolve DataFrame com as mesmas colunas do
       CSV.

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [ ] Ler o JSON
  [ ] Converter para DataFrame no mesmo formato do csv_reader

ESTRUTURA SUGERIDA:
  def read_json_telemetry(path: str) -> pd.DataFrame

DEPENDE DE:
  - utils/file_utils.py

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""

import numpy as np
import pandas as pd

from utils.file_utils import read_json


def read_librecorsa_json(path: str) -> pd.DataFrame:
    """Lê um JSON do LibreCorsa e retorna um DataFrame com as colunas canônicas."""
    # 1. Ler o JSON (já temos essa função pronta)
    lap_data = read_json(path)

    # 2. Validar se tem o campo "data"
    if "data" not in lap_data:
        raise ValueError(f"Arquivo {path} não tem o campo 'data'")

    # 3. Pegar o array achatado
    data = lap_data["data"]

    # 4. Reorganizar em matriz de 14 colunas (NOVO: reshape)
    matriz = np.array(data).reshape(-1, 14)

    # 5. Selecionar as colunas que o contrato pede (NOVO: fatiamento)
    # Colunas: 0=timestamp, 1=distance, 2=pos_x, 4=pos_z, 9=speed, 10=throttle, 11=brake
    colunas_selecionadas = matriz[:, [0, 1, 2, 4, 9, 10, 11]]

    # 6. Criar DataFrame com os nomes das colunas do contrato
    df = pd.DataFrame(
        colunas_selecionadas,
        columns=["timestamp", "distance_m", "pos_x", "pos_z", "speed_kmh", "throttle", "brake"],
    )

    # 7. Adicionar coluna de accel_x com NaN (NOVO: np.full)
    df["accel_x"] = np.full(len(df), np.nan)

    # 8. Retornar o DataFrame
    return df
