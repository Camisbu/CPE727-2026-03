# Auditoria do ZIP recebido

## O que foi verificado

- Foram recebidos **133 itens de arquivo** em `GITHUB_CPE727_6_MODELOS_Camila.zip` (incluindo README e manifesto).
- Os 12 arquivos `.py` originais passaram por verificação de sintaxe Python; os três `.ipynb` são JSON válido. **Isso não significa que tenham sido executados fora do CDI**.
- O conjunto `analise_qualitativa/` contém previsões individuais para **seis modelos** (11.971 notícias por modelo) e métricas dos cinco blocos.
- Os identificadores de artigo, rótulos e blocos são auditados por `ferramentas/verificar_resultados.py`.
- As métricas de NorBERTo seeds 43/44 podem ser verificadas em `outputs/repeticoes/seed43/` e `seed44/` e seus CSVs.
- Não foram encontrados, por inspeção textual simples, padrões típicos de tokens de API, senhas ou e-mails; não é garantia de ausência de material restrito.

## Lacunas reais do ZIP original

1. **`experimentos_norberto_seed43.py` e `experimentos_norberto_seed44.py` não estão incluídos.** Os scripts originais `avaliar_norberto_seed43.py`/`seed44.py` os importam e, por isso, **não executam diretamente** sem tais módulos. Não foram inventados substitutos como se fossem os arquivos originais.
2. **`outputs/experimentos_contexto_longo/indices_divisao_42.npz` não foi exportado.** O original era usado para verificar a identidade dos particionamentos. Um utilitário opcional `ferramentas/reconstruir_indices.py` consegue **recriá-lo a partir da base pública**, após conferir o fingerprint com os arquivos de configuração, mas o arquivo recriado não é apresentado como cópia do original.
3. **Checkpoints finamente ajustados não estavam no ZIP** (só alguns metadados de configuração). O pacote não permite inferência com os pesos originais sem obter os checkpoints.
4. **Execuções BERTimbau seeds 43/44** têm scripts de avaliação preservados, mas os CSVs completos de métricas/predições individuais dessas seeds não estavam presentes na exportação (os resultados foram apresentados em logs na conversa).
5. A avaliação de teste da regressão foi realizada no Jupyter; o script original `baseline_folha_completo.py` termina na **validação**. Incluiu-se um **utilitário novo e separado** que ajusta a regressão e avalia o teste com os mesmos procedimentos, preservando o original.
6. Os notebooks BiLSTM preservam células exploratórias/histórico e alguns outputs de erro antigos; não foram tratados como notebooks enxutos de reprodução sequencial.
7. Os scripts fazem referência a caminhos do CDI e a um ambiente específico. `requirements_original.txt` contém versões registradas em um momento do projeto que podem não coincidir com o kernel utilizado para NorBERTo (PyTorch 2.6.0+cu124 documentado no log).
8. Os scripts originais `avaliar_bertimbau_seed43.py` e `avaliar_bertimbau_seed44.py` fixam CPU **para a avaliação**. Isso não comprova que o treinamento desses modelos tenha ocorrido fora da GPU. Os scripts originais foram preservados sem alteração.

## Organização da entrega

- Excluímos **saídas de pilotos**, cache `.ipynb_checkpoints`, e arquivos de tokenizadores duplicados (`tokenizer.json` etc.); os modelos pré-treinados têm identificadores HF indicados nos códigos.
- **Nenhum script principal foi reescrito.** Os scripts exploratórios foram movidos para `historico_exploratorio/` sem mudar seus conteúdos.
- Criamos utilitários próprios em `ferramentas/`, identificados como **adicionais**, não como arquivos originais do experimento.
- Mantivemos os caminhos `outputs/experimentos_contexto_longo/...` e `outputs/repeticoes/...` para não confundir os modelos ou seeds.

## Publicação responsável

O ZIP veio de um ambiente corporativo. Confirme autorização para exportar os scripts e resultados, mesmo quando tratam de uma base pública. Verifique notebooks e arquivos individualmente antes do upload. Não publique segredos, informações internas ou material que não esteja autorizado.
