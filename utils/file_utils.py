"""
ARQUIVO: utils/file_utils.py
FASE 1: Utilitários base

PAPEL: Leitura/escrita de arquivos em geral.

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [ ] Checar se arquivo existe e tem a extensão esperada
  [ ] Ler um JSON
  [ ] Escrever um JSON

ESTRUTURA SUGERIDA:
  def has_extension(path: str, ext: str) -> bool
  def read_json(path: str) -> dict
  def write_json(path: str, data: dict) -> None

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""

import json
from pathlib import Path


def has_extension(path: str, ext: str) -> bool:
    """verifica o sufixo do path e compara com o esperado"""
    file = Path(path)
    return file.suffix == ext


def read_json(path: str) -> dict:
    with open(path, encoding="utf-8") as file:
        data = json.load(file)
    return data


def write_json(path: str, data: dict) -> None:
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)
