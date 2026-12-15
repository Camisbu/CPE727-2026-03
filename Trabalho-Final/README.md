# Trabalho final — Modelos generativos no *crack* do ATLAS

Artigo e apresentação da disciplina CPE727 Aprendizado Profundo (PEE/COPPE/UFRJ). O trabalho compara WGAN-GP, R3GAN e VAE na geração de anéis do *Ringer* de elétrons e jatos na região do *crack* do calorímetro do ATLAS (1,37 ≤ |η| < 1,54; 30 < E_T < 40 GeV). O critério principal é o TSTR (SP, P_D e F_A), complementado por testes estatísticos anel a anel. Os resultados são média ± desvio em 10 partições.

```text
Trabalho-Final/
├── README.md
├── artigo/
│   ├── artigo.pdf          # versão compilada (IEEEtran, português)
│   ├── main.tex            # preâmbulo e ordem das seções
│   ├── macros.tex
│   ├── secoes/             # uma seção por arquivo
│   └── tabelas/
├── apresentacao/
│   ├── apresentacao.pdf    # 15 slides
│   ├── main.tex            # Beamer, tema DEXPI
│   └── tikz/               # figuras TikZ dos slides
└── codigo/                 # código dos experimentos (ramo baseline-4b de WGAN-TCC)
    ├── models/  training/  TSTR/  analise/
    ├── scripts/            # submissão no cluster Slurm
    └── notebooks/
```

Só os arquivos `.tex` e os PDFs foram incluídos. Ficaram de fora as figuras, o `referencias.bib`, o tema Beamer (`.sty`) e as imagens do template, necessários para recompilar. A pasta `codigo/` não traz os resultados dos experimentos (`outputs/`: checkpoints, métricas e figuras), que somam cerca de 1,9 GB, nem os dados, que não são versionados.
