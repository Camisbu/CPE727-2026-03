# Análise das previsões e dos erros

Esta pasta contém **análises derivadas das previsões já salvas**, e não novos treinamentos. É usada para comparar artigos e erros dos seis modelos no mesmo conjunto de teste reservado.

## Como interpretar os arquivos

- **`*_previsoes_teste.csv`:** previsão por notícia, com identificador estável, bloco de avaliação, categoria real, categoria prevista e indicação de acerto.
- **`*_cinco_blocos.csv`:** acurácia e F1 macro em **cinco grupos disjuntos** do mesmo teste. Não são cinco treinamentos nem validação cruzada.
- Os demais arquivos documentam comparações pareadas e exemplos concretos de erros.

## NorBERTo 128: por que aparece também em outra pasta?

| Aqui: avaliação complementar | Lá: resultado original |
|---|---|
| [`norberto_128_previsoes_teste.csv`](norberto_128_previsoes_teste.csv) | [`norberto_base_128/previsoes_teste_final.csv`](../outputs/experimentos_contexto_longo/norberto_base_128/previsoes_teste_final.csv) |
| [`norberto_128_cinco_blocos.csv`](norberto_128_cinco_blocos.csv) | [`norberto_base_128/metricas_teste_final.json`](../outputs/experimentos_contexto_longo/norberto_base_128/metricas_teste_final.json) |

**É o mesmo NorBERTo Base 128, seed 42.** A pasta `outputs/experimentos_contexto_longo/` contém os arquivos originais do experimento, que serve como **controle de entrada curta** frente ao NorBERTo 8192. Esta pasta contém as versões alinhadas para comparação e o resumo por blocos.

A análise dos cinco blocos foi realizada **sem retreinamento**. Consulte o [mapa dos experimentos](../MAPA_DOS_EXPERIMENTOS.md) e o [índice da série de contexto](../outputs/experimentos_contexto_longo/README.md).
