# Contribuindo

Obrigado por contribuir com o Analisador de Voltas GT3!

## Preparando o ambiente

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Antes de começar

1. Leia o `README.md` e o `docs/CONTRACTS.md` (nomes, tipos, unidades e assinaturas).
2. Escolha uma tarefa em `docs/ROADMAP.md` ou abra uma issue descrevendo o que pretende fazer.
3. Para mudanças que alterem a estrutura de pastas ou os contratos, **abra uma issue antes**.

## Padrões de código

- Nomes (variáveis, funções, classes) em inglês; comentários e docstrings em português.
- PEP 8, type hints em funções públicas e funções curtas com uma responsabilidade.
- Sem números mágicos: use `core/constants.py`.
- `core/` nunca importa `gui/` (ver regras de dependência no `CONTRACTS.md`).

## Checklist do Pull Request

- [ ] `ruff format .` aplicado
- [ ] `ruff check .` sem erros
- [ ] `pytest` passando, com testes para o código novo
- [ ] `docs/CONTRACTS.md` atualizado, se algum contrato mudou
- [ ] Cabeçalho do arquivo e `docs/ROADMAP.md` atualizados

## Uso de agentes de IA

O arquivo `AGENTS.md` descreve como agentes de IA devem atuar no repositório (guia e revisão).
Independentemente de quem escreveu o código, o autor do PR é responsável por entendê-lo e explicá-lo.

## Licença

Ao contribuir, você concorda que sua contribuição seja licenciada sob a [MIT](LICENSE).
