# Roadmap: ordem sugerida para escrever os arquivos

Cada arquivo é pequeno de propósito (uma responsabilidade só), o que facilita implementar e revisar aos poucos.

Antes de começar, leia `docs/CONTRACTS.md` (é a fonte da verdade dos nomes e formatos).


## Fase 1 - Utilitários base

- [ ] `utils/units.py` - Conversões de unidade e formatação de tempo.
- [ ] `utils/math_utils.py` - Funções matemáticas simples reutilizáveis.
- [ ] `utils/file_utils.py` - Leitura/escrita de arquivos em geral.
- [ ] `utils/logger.py` - Configura o logger do projeto (mensagens no terminal).

## Fase 2 - Modelos de dados

- [ ] `core/constants.py` - Constantes globais (nada de 'números mágicos' espalhados pelo código).
- [ ] `core/models/corner.py` - Dataclass que representa UMA curva da pista.
- [ ] `core/models/track.py` - Dataclass que representa uma PISTA (nome, comprimento, curvas, volta ideal).
- [ ] `core/models/lap.py` - Dataclass que representa UMA volta do usuário.
- [ ] `core/models/analysis_result.py` - Dataclass com o resultado FINAL de uma análise (é o que a GUI exibe).
- [ ] `core/models/comparison_result.py` - Dataclass com o resultado da comparação volta x referência (saída do comparator).

## Fase 3 - Parser (ler e limpar o CSV)

- [ ] `core/parser/csv_reader.py` - Lê o arquivo CSV bruto e devolve um DataFrame.
- [ ] `core/parser/json_reader.py` - (Opcional) Lê telemetria em formato JSON e devolve DataFrame com as mesmas colunas do CSV.
- [ ] `core/parser/column_mapper.py` - Padroniza nomes de colunas (cada simulador exporta de um jeito).
- [ ] `core/parser/validator.py` - Valida se o DataFrame tem o que precisamos.
- [ ] `core/parser/cleaner.py` - Limpa os dados.
- [ ] `core/parser/lap_splitter.py` - Separa várias voltas que vêm no mesmo arquivo.
- [ ] `core/parser/loader.py` - Junta o parser inteiro: ler -> mapear -> validar -> limpar -> separar voltas.

## Fase 4 - Reamostragem e referência (volta ideal)

- [ ] `core/resampler.py` - Reamostra uma volta numa grade de distância fixa (interpolação linear). Usado pela REFERÊNCIA e pelo COMPARADOR.
- [ ] `core/reference/track_loader.py` - Carrega o JSON de uma pista e devolve um objeto Track.
- [ ] `core/reference/reference_selector.py` - Escolhe as melhores voltas (top 10%). Usado só pela ferramenta tools/build_reference.py.
- [ ] `core/reference/reference_median.py` - Calcula a volta de referência = mediana ponto a ponto das melhores voltas. Usado só por tools/build_reference.py.
- [ ] `tools/build_reference.py` - Script de linha de comando que GERA o JSON de uma pista a partir de vários CSVs (roda 1x, fora do app).

## Fase 5 - Comparador (alinhar e calcular deltas)

- [ ] `core/comparator/aligner.py` - Alinha volta do usuário e referência na mesma grade.
- [ ] `core/comparator/delta_time.py` - Calcula o delta de TEMPO acumulado ao longo da volta.
- [ ] `core/comparator/delta_speed.py` - Calcula o delta de VELOCIDADE ponto a ponto.
- [ ] `core/comparator/comparator.py` - Orquestra a comparação completa (usa os outros arquivos da pasta).

## Fase 6 - Métricas

- [ ] `core/metrics/sector_times.py` - Calcula o tempo de cada setor.
- [ ] `core/metrics/corner_speeds.py` - Velocidade mínima em cada curva.
- [ ] `core/metrics/braking_points.py` - Detecta os pontos de frenagem.
- [ ] `core/metrics/line_efficiency.py` - Eficiência de traçado (distância extra percorrida).
- [ ] `core/metrics/summary.py` - Junta todas as métricas num AnalysisResult.

## Fase 7 - GUI - peças pequenas (widgets)

- [ ] `gui/theme.py` - Cores e fontes da interface (um lugar só para mudar o visual).
- [ ] `gui/app_state.py` - Guarda o estado atual do app (pista, arquivo, voltas, resultado).
- [ ] `gui/dialogs/file_dialog.py` - Janela de escolher arquivo CSV/JSON.
- [ ] `gui/dialogs/error_dialog.py` - Janela de mensagem de erro amigável.
- [ ] `gui/widgets/mpl_canvas.py` - Canvas base do Matplotlib embutido no Qt (reaproveitado pelos gráficos).
- [ ] `gui/widgets/track_selector.py` - Combo box para escolher a pista.
- [ ] `gui/widgets/file_loader_widget.py` - Botão 'Importar telemetria' + nome do arquivo escolhido.
- [ ] `gui/widgets/lap_selector.py` - Lista/combo para escolher qual volta analisar.
- [ ] `gui/widgets/heatmap_colors.py` - Converte delta (ganho/perda) em cor.
- [ ] `gui/widgets/heatmap_widget.py` - Mapa da pista colorido pelo delta.
- [ ] `gui/widgets/speed_chart.py` - Gráfico de velocidade: usuário x referência sobrepostos.
- [ ] `gui/widgets/delta_chart.py` - Gráfico do delta de tempo acumulado.
- [ ] `gui/widgets/stat_card.py` - Um 'card' de métrica (título + valor).
- [ ] `gui/widgets/stats_panel.py` - Painel com vários StatCards (tempo, setores, eficiência).
- [ ] `gui/widgets/corners_table.py` - Tabela de curvas: nome, vel. mínima, delta.

## Fase 8 - GUI - juntar tudo e rodar

- [ ] `gui/workers/analysis_worker.py` - Roda a análise numa thread separada para a janela não travar.
- [ ] `gui/main_window.py` - Janela principal: só MONTA o layout com os widgets prontos.
- [ ] `main.py` - Ponto de entrada: cria QApplication e abre a MainWindow.

## Fase 9 - Testes

- [ ] `tests/conftest.py` - Fixtures compartilhadas do pytest.
- [ ] `tests/test_utils.py` - Testes de units.py e math_utils.py.
- [ ] `tests/test_parser.py` - Testes do parser.
- [ ] `tests/test_reference.py` - Testes da referência.
- [ ] `tests/test_comparator.py` - Testes do comparador.
- [ ] `tests/test_metrics.py` - Testes das métricas.
- [ ] `tests/test_resampler.py` - Testes do resampler.

> As fases 1 a 6 não precisam de interface gráfica: dá para testar tudo só no terminal.

## Ao terminar CADA arquivo

1. `ruff format .` e `ruff check .`
2. `pytest` (quando houver teste)
3. Solicite a revisão (humana ou de um agente de IA, conforme o `AGENTS.md`)
4. Marque o `[x]` aqui e no cabeçalho do arquivo
