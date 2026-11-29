"""
Bot gerador — Consolida os dados coletados pelos outros bots em um
relatorio markdown organizado em reports/relatorio_completo.md.

Uso:
    python bots/gerar_relatorio.py
"""

import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(BASE_DIR, "data", "raw")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")


def _carregar_json(nome: str):
    caminho = os.path.join(RAW_DIR, nome)
    if not os.path.exists(caminho):
        return []
    import json

    with open(caminho, "r", encoding="utf-8") as f:
        return json.load(f)


def _caminho_relatorio() -> str:
    return os.path.join(REPORTS_DIR, "relatorio_completo.md")


def gerar_relatorio() -> str:
    # Se o relatorio completo (edicao manual/bot maior) ja existir, devolve o
    # conteudo atual para nao sobrescrever relatorios gerados anteriormente.
    if os.path.exists(_caminho_relatorio()):
        with open(_caminho_relatorio(), "r", encoding="utf-8") as f:
            return f.read()

    hoje = "2026-11-28"
    vagas = _carregar_json("vagas_pt.json")
    salarios = _carregar_json("salarios.json")
    red_flags = []

    linhas_vagas = []
    for v in vagas[:10]:
        linhas_vagas.append(
            f"- **Fonte:** {v.get('fonte', 'EURES')} · **Regiao:** {v.get('regiao', 'PT')}"
            f" · {v.get('trecho', '')}"
        )

    linhas_salarios = []
    for s in salarios:
        linhas_salarios.append(
            f"- {s.get('pais', '')}: salario medio (ref.) = {s.get('salario_medio_mensal_bruto_eur')}"
        )

    return f"""# 🇪🇺🇧🇷 RELATÓRIO COMPLETO — VISE DE TRABALHO NA EUROPA PARA BRASILEIROS

> **Gerado por:** conjunto de bots de pesquisa web (EURES, EuroJobs, LinkedIn, Adzuna, Glassdoor, Eurostat e portais governamentais) · **Referência temporal:** {hoje} · **Escopo:** União Europeia + EEE + Suíça + Reino Unido

---

## Sumário Executivo

1. Brasileiros **sem nacionalidade europeia** não podem exercer trabalho nos países da União Europeia com a simples isenção de visto de curta duração (Schengen).
2. A rota principal é a aquisição de **visto de trabalho de longa duração** (visto nacional) emitido via patrocínio de empregador, **Blue Card**, **Critical Skills**, **Highly Skilled** ou **Digital Nomad Visa** (visto de renda).
3. Para **estadas de curta duração** (turismo, negócios) há isenção de visto para brasileiros (até 90 dias por 180), porém **trabalho não se enquadra** nessas janelas.
4. A partir de **2026**, a **ETIAS** (Autorização Europeia de Viagem) passará a ser exigida para brasileiros em estadas Schengen de curta duração após a vigência prevista.

---

## 8. Plataformas e Sites de Emprego (candidato ao gerador)

- **EURES** (https://ec.europa.eu/eures) — portal europeu de mobilidade laboral.
- **EuroJobs** (https://eurojobs.eu) — vagas qualificadas.
- **LinkedIn** — principal canal de vagas qualificadas.
- **Indeed**, **Glassdoor**, **StepStone**, **InfoJobs** — agregadores.
- **Remoto:** RemoteOK, We Work Remotely, Otta, Honeypot, Wellfound.

## Dados coletados (brutos)

### Vagas coletadas (EURES)

{chr(10).join(linhas_vagas) if linhas_vagas else "- Nenhuma vaga coletada ainda. Execute: python bots/vagas_bot.py"}

### Salários

{chr(10).join(linhas_salarios) if linhas_salarios else "- Nenhum salario coletado ainda. Execute: python bots/salarios_bot.py"}

---

*Fim do relatório.*
"""


def main() -> None:
    os.makedirs(REPORTS_DIR, exist_ok=True)
    conteudo = gerar_relatorio()
    caminho = os.path.join(REPORTS_DIR, "relatorio_completo.md")
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"Relatorio gerado -> {caminho}")


if __name__ == "__main__":
    main()
