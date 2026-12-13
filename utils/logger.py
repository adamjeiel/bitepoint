"""
ARQUIVO: utils/logger.py
FASE 1: Utilitários base

PAPEL: Configura o logger do projeto (mensagens no terminal).

CONTRATO: nomes, tipos e unidades estão em docs/CONTRACTS.md (não invente outros).

PRECISA FAZER:
  [ ] Criar função que devolve um logger com formato padrão

ESTRUTURA SUGERIDA:
  def get_logger(name: str) -> logging.Logger

AO TERMINAR: rode `ruff check .`, `ruff format .` e `pytest`; depois solicite a revisão.
"""

import logging


def get_logger(name: str) -> logging.Logger:
    """Cria e configura um logger com formato padrão para o terminal."""
    logger = logging.getLogger(name)
    if not logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter("%(name)s - %(levelname)s - %(message)s")
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
    return logger
