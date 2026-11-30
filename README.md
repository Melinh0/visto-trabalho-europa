# 🇪🇺🇧🇷 Visto de Trabalho na Europa — Relatório Automatizado

Repositório com um pipeline de bots de pesquisa web e um relatório formal (ABNT) sobre como brasileiros conseguem visto de trabalho na Europa, com análise separada para as formações de **Ciência da Computação** e **Biotecnologia**.

## 📁 Estrutura do Projeto

```
visto-trabalho-europa/
├── bots/                       # Pipeline de coleta de dados
│   ├── config.py               # Caminhos, fontes e lista de países-alvo
│   ├── utils.py                # Helpers de I/O, HTTP e logging
│   ├── vagas_bot.py            # Coleta de vagas de emprego (EURES + base curada)
│   ├── vistos_bot.py           # Rotas de visto e requisitos por país
│   ├── salarios_bot.py         # Salários mínimos nacionais e faixas setoriais
│   ├── impostos_bot.py         # Tributação comparada
│   ├── plataformas_bot.py      # Plataformas de emprego e palavras-chave
│   ├── perfis_bot.py           # Perfis profissionais, empresas-alvo e adequação
│   ├── golpes_bot.py           # Red flags e verificação de URLs
│   ├── gerar_relatorio.py      # Sintetiza os dados em Markdown e DOCX
│   ├── run_all.py              # Orquestra todo o pipeline
│   └── requirements.txt
├── data/raw/                   # Dados coletados em JSON (saída dos bots)
├── reports/                    # Relatórios finais (somente aqui)
│   ├── relatorio.md            # Relatório em Markdown (estrutura ABNT)
│   └── relatorio.docx          # Relatório em Word (estrutura ABNT)
└── README.md
```

## 🚀 Como Executar

```bash
cd bots
pip install -r requirements.txt
python run_all.py
```

O pipeline executa 7 etapas e ao final escreve:

- `reports/relatorio.md`
- `reports/relatorio.docx`

Os dados intermediários ficam em `data/raw/*.json` e são a base de todo o relatório.

## 🤖 Os 8 Bots

| Bot | Arquivo | O que coleta |
|---|---|---|
| Vagas | `vagas_bot.py` | Vagas por país, empresa, cidade, área, modalidade e perfil |
| Vistos | `vistos_bot.py` | 26 rotas de visto com renda mínima, taxa, prazo e patrocínio |
| Salários | `salarios_bot.py` | Mínimos nacionais, médias setoriais e faixas por cargo |
| Impostos | `impostos_bot.py` | IR, contribuição social e regimes especiais |
| Plataformas | `plataformas_bot.py` | Portais de emprego e termos de busca |
| Perfis | `perfis_bot.py` | Skills, certificações, empresas-alvo e ranking de adequação |
| Golpes | `golpes_bot.py` | Sinais de fraude e verificações recomendadas |
| Gerador | `gerar_relatorio.py` | Consolida tudo nos dois formatos de relatório |

## 📄 Estrutura do Relatório

1. Introdução (objeto, metodologia, indicadores coletados, fontes)
2. Panorama dos Vistos de Trabalho
3. Perfil Profissional: Ciência da Computação
4. Perfil Profissional: Biotecnologia
5. Perfil Híbrido: Intersecção das Duas Formações
6. Tributação Comparada
7. Mercado de Trabalho: Vagas Coletadas
8. Salários e Referências de Mercado
9. Empresas e Instituições-Alvo
10. Plataformas de Busca e Palavras-Chave
11. Segurança: Golpes e Red Flags
12. Plano de Ação
13. Referências

## 🌐 Fontes Primárias

| Fonte | URL |
|---|---|
| EURES — Portal Europeu de Mobilidade Laboral | https://ec.europa.eu/eures |
| Eurostat — Estatísticas da UE | https://ec.europa.eu/eurostat |
| Comissão Europeia — Tributação e Alfândega | https://taxation-customs.ec.europa.eu |
| Nature Jobs — Vagas científicas | https://nature.jobs |

## 🎯 Objetivo

Servir de estudo estratégico e documentado para brasileiros que buscam trabalho na Europa sem nacionalidade europeia, oferecendo comparativo de vistos, salários, tributos, mercado de trabalho e rotas por perfil profissional.