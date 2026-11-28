# 🇪🇺🇧🇷 visto-trabalho-europa

Repositório com **bots de pesquisa web** e **relatório completo** sobre como conseguir visto de trabalho na Europa para brasileiros.

## 📁 Estrutura

```
visto-trabalho-europa/
├── bots/
│   ├── vagas_bot.py        # Coleta de vagas (EURES, EuroJobs, LinkedIn...)
│   ├── salarios_bot.py      # Coleta de salarios por pais
│   ├── golpes_bot.py        # Verificacao de red flags / golpes
│   ├── gerar_relatorio.py   # Gera o relatorio markdown consolidado
│   └── requirements.txt
├── reports/
│   └── relatorio_completo.md   # Relatorio gerado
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

O arquivo `reports/relatorio_completo.md` consolida:

- Visas de trabalho por pais (Digital Nomad, Blue Card, Critical Skills, Work permit)
- Taxas, requisitos, salarios medicos e tributacao
- Plataformas de emprego e sinais de golpe

## 🎯 Objetivo

Servir de **estudo estrategico** para brasileiros que buscam trabalho na Europa sem nacionalidade europeia, com comparativo de custos, salarios e vias de entrada.

---

*Fim do repositorio.*
