# 🇪🇺🇧🇷 Visto de Trabalho na Europa — Relatório Automatizado

Repositório com um pipeline de bots de pesquisa web e um relatório formal (ABNT) sobre como brasileiros conseguem visto de trabalho na Europa, com análise separada para as formações de **Ciência da Computação** e **Biotecnologia**.

## 📁 Estrutura do Projeto

```
visto-trabalho-europa/
├── bots/                          # Pipeline de coleta de dados
│   ├── config.py                  # Caminhos, fontes e lista de países-alvo
│   ├── utils.py                   # Helpers de I/O, HTTP e logging
│   ├── eurostat_bot.py            # DADOS OFICIAIS: salários mínimos, taxas e setoriais
│   ├── fontes_online_bot.py       # VAGAS REAIS: Arbetsförmedlingen, Remote OK, Jobicy, Arbeitnow
│   ├── vagas_bot.py               # Base curada de vagas (fallback por país)
│   ├── vistos_bot.py              # Rotas de visto e requisitos por país
│   ├── salarios_bot.py            # Salários de referência e faixas setoriais
│   ├── impostos_bot.py            # Tributação comparada
│   ├── plataformas_bot.py         # Plataformas de emprego e palavras-chave
│   ├── perfis_bot.py              # Perfis profissionais, empresas-alvo e adequação
│   ├── golpes_bot.py              # Red flags e verificação de URLs
│   ├── gerar_relatorio.py         # Sintetiza os dados em Markdown e DOCX
│   ├── run_all.py                 # Orquestra todo o pipeline
│   └── requirements.txt
├── data/raw/                      # Dados coletados em JSON (saída dos bots)
├── reports/                       # Relatórios finais (somente aqui)
│   ├── relatorio.md               # Relatório em Markdown (estrutura ABNT)
│   └── relatorio.docx             # Relatório em Word (estrutura ABNT)
└── README.md
```

## 🚀 Como Executar

```bash
cd bots
pip install -r requirements.txt
python run_all.py
```

O pipeline executa 9 etapas e ao final escreve:

- `reports/relatorio.md`
- `reports/relatorio.docx`

Os dados intermediários ficam em `data/raw/*.json` e são a base de todo o relatório.

## 🌐 Fontes Online Reais

| Fonte | Endpoint | Dados obtidos |
|---|---|---|
| **Eurostat** (API oficial UE) | `ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/` | Salários mínimos nacionais (`earn_mw_cur`, até 2026-S2), taxas efetivas de IR (`earn_nt_taxrate`, até 2025), salários medianos por setor NACE (`earn_ses_pub2n`, 2022) |
| **Arbetsförmedlingen** (agência pública sueca) | `jobsearch.api.jobtechdev.se/search` | Vagas reais da Suécia com empresa, cidade, data de publicação e ocupação classificada |
| **Remote OK** | `remoteok.com/api` | Vagas remotas globais com faixa salarial em USD e tags |
| **Jobicy** | `jobicy.com/api/v2/remote-jobs` | Vagas remotas com cobertura europeia |
| **Arbeitnow** | `api.arbeitnow.com/api/job-openings` | Vagas na Alemanha (indisponível em alguns ambientes de rede) |

## 🤖 Os 10 Bots

| Bot | Arquivo | O que coleta |
|---|---|---|
| Eurostat | `eurostat_bot.py` | Salários mínimos oficiais, taxas efetivas de IR e salários por setor NACE |
| Vagas online | `fontes_online_bot.py` | Vagas reais de 4 APIs públicas, com fonte e data de publicação |
| Vagas (curada) | `vagas_bot.py` | Base de referência por país e empresa |
| Vistos | `vistos_bot.py` | 26 rotas de visto com renda mínima, taxa, prazo e patrocínio |
| Salários | `salarios_bot.py` | Médias setoriais de referência e 12 faixas por cargo |
| Impostos | `impostos_bot.py` | IR, contribuição social e regimes especiais |
| Plataformas | `plataformas_bot.py` | 10 portais de emprego e palavras-chave por perfil |
| Perfis | `perfis_bot.py` | Skills, certificações, empresas-alvo e ranking de adequação |
| Golpes | `golpes_bot.py` | Sinais de fraude e verificações recomendadas |
| Gerador | `gerar_relatorio.py` | Consolida tudo nos dois formatos de relatório |

## 📄 Estrutura do Relatório

1. Introdução (objeto, metodologia, indicadores, fontes)
2. **Procedência dos dados** — o que é online e o que é curado
3. **Dados oficiais Eurostat** — salários mínimos, taxas e setoriais
4. Panorama dos vistos de trabalho
5. Perfil profissional: Ciência da Computação
6. Perfil profissional: Biotecnologia
7. Perfil híbrido: intersecção das duas formações
8. Tributação comparada
9. Mercado de trabalho: vagas coletadas
10. Salários e referências de mercado
11. Empresas e instituições-alvo
12. Plataformas de busca e palavras-chave
13. Segurança: golpes e red flags
14. Plano de ação
15. Referências

## 🎯 Objetivo

Servir de estudo estratégico e documentado para brasileiros que buscam trabalho na Europa sem nacionalidade europeia, oferecendo comparativo de vistos, salários, tributos, mercado de trabalho e rotas por perfil profissional — com dados oficiais coletados em tempo real e rastreabilidade completa da origem de cada número.