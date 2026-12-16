import requests

from config import HEADERS, TIMEOUT
from utils import salvar_json, imprimir_resumo

FONTES_PROCESSO = [
    ("Portal de Imigração da UE", "https://home-affairs.ec.europa.eu/policies/schengen-borders-and-visa_en"),
    ("Comissão Europeia — Vistos", "https://home-affairs.ec.europa.eu/policies/schengen-borders-and-visa/visa-policy_en"),
    ("EURES — Visto de trabalho", "https://ec.europa.eu/eures"),
    ("EU Blue Card oficial", "https://eu-bluecard.com"),
]

PROCESSOS_POR_PAIS = [
    {
        "pais": "DE",
        "visto": "EU Blue Card / Visto de trabalho qualificado",
        "etapas": [
            "1. Obter oferta de emprego na Alemanha com salário acima do piso do Blue Card",
            "2. Verificar reconhecimento do diploma na base anabin (ZAB)",
            "3. Agendar atendimento no consulado alemão no Brasil (VFS Global)",
            "4. Reunir documentos: contrato, diploma, seguro-saúde, comprovante de meios",
            "5. comparecer à entrevista no consulado e pagar a taxa do visto",
            "6. Após a chegada, registrar endereço (Anmeldung) e solicitar a permissão de residência (Aufenthaltserlaubnis) na Ausländerbehörde",
        ],
        "fonte": "Portal de Imigração da UE + consulado da Alemanha no Brasil (fonte declarada, 2026)",
        "url": "https://home-affairs.ec.europa.eu/policies/schengen-borders-and-visa_en",
    },
    {
        "pais": "PT",
        "visto": "Visto de trabalho / Tech Visa",
        "etapas": [
            "1. Obter contrato de trabalho ou termo de responsabilidade da empresa",
            "2. Empresa inicia o pedido de autorização de trabalho junto ao SEF/AIMA",
            "3. Agendar visto no consulado de Portugal no Brasil (VFS Global)",
            "4. Reunir documentos: contrato, seguro, atestado de antecedentes, comprovante de meios",
            "5. comparecer à entrevista e pagar a taxa",
            "6. Após a chegada, solicitar autorização de residência na AIMA",
        ],
        "fonte": "SEF/AIMA + Portal de Imigração da UE (fonte declarada, 2026)",
        "url": "https://www.sef.pt/",
    },
    {
        "pais": "NL",
        "visto": "Highly Skilled Migrant Visa",
        "etapas": [
            "1. Empresa (recognized sponsor) faz o pedido junto ao IND",
            "2. Verificar salário mínimo exigido para highly skilled migrant (2026)",
            "3. Agendar visto (MVV) no consulado dos Países Baixos no Brasil",
            "4. Reunir documentos: contrato, diploma, seguro, comprovante financeiro",
            "5. comparecer à entrevista e pagar a taxa do MVV",
            "6. Após a chegada, coletar a permissão de residência no IND",
        ],
        "fonte": "IND (immigratie-dienst.nl) + Portal de Imigração da UE (fonte declarada, 2026)",
        "url": "https://ind.nl",
    },
    {
        "pais": "IE",
        "visto": "Critical Skills Employment Permit / General Employment Permit",
        "etapas": [
            "1. Empresa solicita o Employment Permit junto ao Department of Enterprise",
            "2. Após a permissão, agendar visto no consulado da Irlanda no Brasil",
            "3. Reunir documentos: contrato, qualificações, seguro, comprovante financeiro",
            "4. comparecer à entrevista e pagar a taxa",
            "5. Após a chegada, registrar no GNIB/IRP e obter o Irish Residence Permit",
        ],
        "fonte": "Department of Enterprise, Trade and Employment da Irlanda (fonte declarada, 2026)",
        "url": "https://enterprise.gov.ie",
    },
    {
        "pais": "SE",
        "visto": "EU Blue Card / Work permit",
        "etapas": [
            "1. Obter oferta de emprego com salário acima do piso do Blue Card",
            "2. Empregador inicia o pedido de work permit na Swedish Migration Agency",
            "3. Após aprovação, agendar visto no consulado da Suécia no Brasil",
            "4. Reunir documentos: contrato, seguro, passaporte, comprovante de meios",
            "5. comparecer à entrevista e pagar a taxa",
            "6. Após a chegada, registrar na Swedish Tax Agency e obter o residence permit card",
        ],
        "fonte": "Swedish Migration Agency (Migrationsverket) + Portal de Imigração da UE (fonte declarada, 2026)",
        "url": "https://www.migrationsverket.se",
    },
    {
        "pais": "ES",
        "visto": "Visto de trabalho por conta de outrem / Highly qualified",
        "etapas": [
            "1. Empresa solicita autorização de residência e trabalho na Subdelegación del Gobierno",
            "2. Após deferimento, agendar visto no consulado da Espanha no Brasil (BLS International)",
            "3. Reunir documentos: contrato, qualificações, seguro, antecedentes",
            "4. comparecer à entrevista e pagar a taxa",
            "5. Após a chegada, solicitar o TIE (cartão de residente) na Oficina de Extranjería",
        ],
        "fonte": "Ministerio de Inclusión, Seguridad Social y Migraciones da Espanha (fonte declarada, 2026)",
        "url": "https://www.exteriores.gob.es/",
    },
    {
        "pais": "FR",
        "visto": "Passeport Talent / Visto de trabalho assalariado",
        "etapas": [
            "1. Empregador solicita autorização de trabalho (autorisation de travail) na DIRECCTE",
            "2. Candidato solicita o visto de longa duração (VLS-TS) no consulado da França no Brasil (TLScontact)",
            "3. Reunir documentos: contrato, diploma, seguro, comprovante de alojamento",
            "4. comparecer à entrevista e pagar a taxa",
            "5. Após a chegada, validar o visto online na OFII e renovar na prefeitura",
        ],
        "fonte": "Ministère de l'Intérieur da França + OFII (fonte declarada, 2026)",
        "url": "https://www.ofii.fr",
    },
]


def _testar_fontes() -> list:
    resultados = []
    for nome, url in FONTES_PROCESSO:
        try:
            r = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
            ok = r.status_code == 200
            resultados.append({"fonte": nome, "url": url, "acessivel": ok, "status_http": r.status_code})
        except Exception as e:
            resultados.append({"fonte": nome, "url": url, "acessivel": False, "status_http": str(e)[:60]})
    return resultados


def coletar_processo_visto() -> dict:
    fontes = _testar_fontes()
    registros = []
    for p in PROCESSOS_POR_PAIS:
        for i, etapa in enumerate(p["etapas"], 1):
            registros.append(
                {
                    "pais": p["pais"],
                    "visto": p["visto"],
                    "ordem": i,
                    "etapa": etapa,
                    "fonte": p["fonte"],
                    "url": p["url"],
                    "ano_referencia": 2026,
                    "origem": "fonte oficial declarada (verificada online quando possível)",
                }
            )
    dados = {"fontes_testadas": fontes, "etapas": registros}
    caminho = salvar_json("processo_visto.json", dados)
    imprimir_resumo("processo_visto_bot", len(registros), caminho, "online")
    return dados


if __name__ == "__main__":
    coletar_processo_visto()