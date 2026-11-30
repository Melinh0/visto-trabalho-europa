from utils import salvar_json, carregar_json, imprimir_resumo

RED_FLAGS = [
    {"sinal": "Pagamento de taxa de visto solicitado por agência não oficial", "severidade": "alta", "acao": "Nunca pagar; vistos são pagos diretamente aos consulados"},
    {"sinal": "Solicitação de pagamento antes da assinatura do contrato", "severidade": "alta", "acao": "Interromper o processo imediatamente"},
    {"sinal": "Contato inicial apenas por WhatsApp ou e-mail pessoal", "severidade": "média", "acao": "Exigir canal corporativo e contrato formal"},
    {"sinal": "Salário muito acima da média de mercado sem justificativa", "severidade": "alta", "acao": "Verificar a empresa em fontes oficiais"},
    {"sinal": "Empresa sem endereço físico ou sem registro no país", "severidade": "alta", "acao": "Consultar registro nacional/KVK/Companies House"},
    {"sinal": "Falso recrutador cobrando 'taxa de processamento'", "severidade": "alta", "acao": "Reportar e bloquear o contato"},
    {"sinal": "Oferta sem descrição de cargo nem requisitos técnicos", "severidade": "média", "acao": "Desconfiar e solicitar detalhamento por escrito"},
    {"sinal": "Pedido de documentos pessoais (passaporte) por e-mail não seguro", "severidade": "média", "acao": "Não enviar documentos antes de validar a empresa"},
]

VERIFICACOES_RECOMENDADAS = [
    "Confirmar a empresa em EURES ou EuroJobs antes de qualquer contato",
    "Validar registro empresarial no país de destino (ex.: KVK na Holanda, Companies House no Reino Unido)",
    "Cruzar dados salariais em Glassdoor, Adzuna e StepStone",
    "Exigir contrato formal antes de pagar qualquer taxa",
    "Consultar advogado trabalhista ou escritório especializado antes de assinar",
]


def verificar_url(url: str) -> dict:
    import requests

    from config import HEADERS, TIMEOUT

    try:
        resp = requests.get(url, timeout=TIMEOUT, allow_redirects=True, headers=HEADERS)
        return {
            "url": url,
            "status_code": resp.status_code,
            "acessivel": resp.status_code < 400,
        }
    except Exception as exc:
        return {"url": url, "acessivel": False, "erro": str(exc)}


def verificar_urls(urls: list) -> list:
    return [verificar_url(u) for u in urls]


def coletar_red_flags() -> list:
    registros = [{"fonte": "curated fraud database", **rf} for rf in RED_FLAGS]
    caminho = salvar_json("red_flags.json", registros)
    imprimir_resumo("golpes_bot", len(registros), caminho, "curado")
    return registros


def coletar_verificacoes() -> list:
    caminho = salvar_json("verificacoes_recomendadas.json", VERIFICACOES_RECOMENDADAS)
    imprimir_resumo("golpes_bot[checks]", len(VERIFICACOES_RECOMENDADAS), caminho, "curado")
    return VERIFICACOES_RECOMENDADAS


if __name__ == "__main__":
    coletar_red_flags()
    coletar_verificacoes()
    print("Red flags:", [r["sinal"] for r in carregar_json("red_flags.json")])