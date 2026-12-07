import json
import os

from config import RAW_DIR


def salvar_json(nome: str, dados) -> str:
    caminho = os.path.join(RAW_DIR, nome)
    with open(caminho, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=2, default=str)
    return caminho


def carregar_json(nome: str):
    caminho = os.path.join(RAW_DIR, nome)
    if not os.path.exists(caminho):
        return []
    with open(caminho, "r", encoding="utf-8") as f:
        return json.load(f)


def buscar_url(url: str, params: dict | None = None):
    import requests

    from config import HEADERS, TIMEOUT

    try:
        resp = requests.get(url, params=params, headers=HEADERS, timeout=TIMEOUT)
        resp.raise_for_status()
        return resp.text, True
    except Exception:
        return None, False


def imprimir_resumo(nome: str, total: int, caminho: str, status: str = "ok") -> None:
    rotulo = "base de referência" if status == "curado" else status
    print(f"[{nome}] {total} registros ({rotulo}) -> {caminho}")