# Analisador de Voltas GT3 (MVP)

Aplicativo desktop para Linux que analisa telemetria de simuladores de corrida (foco em GT3).
O usuário importa um arquivo de telemetria, o app compara a volta com uma volta de referência
(mediana das 10% melhores voltas) e mostra um dashboard com heatmap, gráficos e métricas.

- **Plataforma:** Linux (desktop)
- **Licença:** FOSS (gratuito e de código aberto)

## Tecnologias

| Para quê | O quê |
|---|---|
| Linguagem | Python 3.10+ |
| Interface | PyQt6 |
| Gráficos | Matplotlib (embutido no Qt) |
| Dados | Pandas + NumPy |
| Qualidade | Ruff (lint + formatação) e Pytest |
| Armazenamento | JSON (pistas e referências) e CSV (entrada do usuário) |

## Instalação

```bash
cd lap_analyzer
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Comandos do dia a dia

```bash
python main.py        # rodar o app
ruff check .          # procurar erros e más práticas
ruff format .         # formatar o código automaticamente
pytest                # rodar os testes
```

## Documentos importantes

| Arquivo | Para quê |
|---|---|
| `docs/CONTRACTS.md` | **Fonte da verdade**: nomes de colunas, modelos, assinaturas, unidades |
| `docs/ROADMAP.md` | Ordem sugerida para escrever os arquivos |
| `AGENTS.md` | Regras para agentes de IA que auxiliem no desenvolvimento e na revisão |

## Estrutura do projeto

```
lap_analyzer/
├── main.py                  # Ponto de entrada
├── AGENTS.md                # Regras para agentes de IA
├── pyproject.toml           # Configuração do ruff e do pytest
├── docs/                    # CONTRACTS.md e ROADMAP.md
├── core/                    # Lógica (sem interface gráfica)
│   ├── constants.py
│   ├── resampler.py         # Reamostragem por distância (compartilhado)
│   ├── models/              # Corner, Track, Lap, ComparisonResult, AnalysisResult
│   ├── parser/              # Ler, validar, limpar, separar voltas
│   ├── reference/           # Carregar pista e construir volta de referência
│   ├── comparator/          # Alinhar e calcular deltas
│   └── metrics/             # Setores, velocidade em curvas, frenagens, eficiência
├── gui/                     # Interface PyQt6
│   ├── widgets/             # Peças pequenas (gráficos, cards, tabela)
│   ├── dialogs/             # Janelas de arquivo e erro
│   └── workers/             # Threads de análise
├── tools/
│   └── build_reference.py   # Gera o JSON de referência de uma pista (roda fora do app)
├── data/
│   ├── tracks/              # JSONs das 5 pistas
│   └── samples/             # CSV de exemplo
├── utils/                   # Funções auxiliares
└── tests/                   # Testes com pytest
```

## Como o app funciona

1. **Inicialização:** carrega a lista de pistas (`data/tracks`).
2. **Input:** usuário escolhe a pista e importa o arquivo de telemetria.
3. **Parsing:** `core/parser` lê, valida, limpa e separa as voltas.
4. **Comparação:** `core/comparator` alinha a volta com `Track.reference` por distância.
5. **Análise:** `core/metrics` calcula setores, velocidades mínimas, frenagens e eficiência.
6. **Visualização:** `gui` mostra heatmap, gráficos sobrepostos e tabela de curvas.

A referência (`reference` dentro do JSON da pista) **não é calculada pelo app**: ela é gerada uma vez por
`tools/build_reference.py` a partir de várias voltas rápidas (mediana do top 10%).

## Fluxo de desenvolvimento

O projeto é dividido em arquivos pequenos. Cada um tem um cabeçalho (docstring) com papel, tarefas,
estrutura sugerida e dependências.

1. Escolha um arquivo em `docs/ROADMAP.md`.
2. Leia o cabeçalho e o trecho correspondente em `docs/CONTRACTS.md`.
3. Implemente seguindo os contratos.
4. Rode `ruff format .`, `ruff check .` e `pytest`.
5. Solicite revisão (ruff, clean code, consistência com os contratos e funcionalidade).
6. Marque o item no roadmap e no cabeçalho do arquivo.

Arquivos maiores (`main_window.py`, `comparator.py`, `heatmap_widget.py`) têm marcadores `# SEÇÃO N`
para permitir implementação em partes.

O `AGENTS.md` define como agentes de IA devem atuar neste repositório (guia e revisão).

## Status

Estrutura inicial: os arquivos de código contêm apenas cabeçalhos. Pendências:

- Preencher `length_m` e `corners` dos JSONs de `data/tracks/` e gerar as referências com `tools/build_reference.py`.
- Reunir CSVs reais de telemetria (com `pos_x` e `pos_z`) para testar o app.

## Contribuindo

Veja o [CONTRIBUTING.md](CONTRIBUTING.md).

## Licença

[MIT](LICENSE)
