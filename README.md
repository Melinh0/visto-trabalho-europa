# 🇪🇺🇧🇷 visto-trabalho-europa

Repositório com **bots de pesquisa web** e **relatório completo** sobre como conseguir visto de trabalho na Europa para brasileiros.

## 📁 Estrutura

```
visto-trabalho-europa/
├── bots/
│   ├── vagas_bot.py        # Coleta de vagas (EURES, EuroJobs, LinkedIn...)
│   ├── salarios_bot.py      # Coleta de salarios por pais
│   ├── golpes_bot.py        # Verificacao de red flags / golpes
│   ├── gerar_relatorio.py   # Gera o relatorio consolidado
│   └── requirements.txt
├── relatorio.md            # Relatório em formato Markdown (ABNT)
├── relatorio.docx          # Relatório em formato Word (DOCX)
├── reports/
│   └── relatorio_completo.md   # Relatorio gerado (versão anterior)
├── data/
│   └── .gitkeep
└── README.md
```

## 🤖 Como rodar os bots

```bash
cd visto-trabalho-europa
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate   # Windows
pip install -r bots/requirements.txt
python bots/vagas_bot.py
python bots/salarios_bot.py
python bots/golpes_bot.py
python bots/gerar_relatorio.py
```

## 📄 Relatório completo

Este repositório contém **dois formatos** de relatório com estrutura formal seguindo as normas da ABNT:

### 📋 Formato Markdown (`relatorio.md`)
Documento completo em Markdown, pronto para visualização no GitHub ou conversão para outros formatos.

### 📄 Formato Word (`relatorio.docx`)
Documento formatado em Word com estrutura ABNT, pronto para impressão ou compartilhamento.

### Antigo (`reports/relatorio_completo.md`)
Versão anterior do relatório, preservada para referência.

### Conteúdo abordado:
- Visas de trabalho por país (Digital Nomad, Blue Card, Critical Skills, Work permit)
- Taxas, requisitos, salários médios e tributação
- Análise separada para **Ciência da Computação** e **Biotecnologia**
- Plataformas de emprego e sinais de golpe
- Custos estimados e cronograma de ação

## 🎯 Objetivo

Servir de **estudo estratégico** para brasileiros que buscam trabalho na Europa sem nacionalidade europeia, com comparativo de custos, salários e vias de entrada.

---

*Fim do repositorio.*
