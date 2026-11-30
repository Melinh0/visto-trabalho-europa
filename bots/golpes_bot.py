RED_FLAGS = [
    "pagamento de taxa de visto",
    "pagamento antes do contrato",
    "whatsapp como canal oficial",
    "salario acima do mercado sem justificativa",
    "empresa sem endereco fisico",
    "falso recrutador",
]


def verificar_url(url: str) -> dict:
    import requests

    try:
        resp = requests.get(url, timeout=10, allow_redirects=True)
        return {
            "url": url,
            "status_code": resp.status_code,
            "acessivel": resp.status_code < 400,
        }
    except Exception as exc:  # noqa: BLE001
        return {"url": url, "acessivel": False, "erro": str(exc)}


def listar_red_flags() -> list:
    return list(RED_FLAGS)


if __name__ == "__main__":
    print("Red flags:", listar_red_flags())
