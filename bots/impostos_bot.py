from config import PAISES_ALVO
from utils import salvar_json, imprimir_resumo

IMPOSTOS_POR_PAIS = {
    "PT": {"ir_min": 0.0, "ir_max": 0.48, "contribuicao_social": 0.11, "regime_especial": "20% flat para renda de trabalho qualificado", "observacao": "NHR encerrado para novos residentes"},
    "ES": {"ir_min": 0.19, "ir_max": 0.47, "contribuicao_social": 0.0635, "regime_especial": "Nenhum", "observacao": "Tributação estadual varia por região"},
    "DE": {"ir_min": 0.14, "ir_max": 0.45, "contribuicao_social": 0.205, "regime_especial": "Adicional de solidariedade de 5,5%", "observacao": "Carga efetiva pode superar 47%"},
    "NL": {"ir_min": 0.0, "ir_max": 0.495, "contribuicao_social": 0.277, "regime_especial": "30% ruling (parcial para expatriados)", "observacao": "Box 1 atinge 36% de referência prática"},
    "IE": {"ir_min": 0.20, "ir_max": 0.52, "contribuicao_social": 0.04, "regime_especial": "Nenhum", "observacao": "Seguro social custeado pelo empregador"},
    "FR": {"ir_min": 0.0, "ir_max": 0.45, "contribuicao_social": 0.177, "regime_especial": "CSG 17,2% + CRDS 0,5%", "observacao": "Cota patronal elevada reduz o salário líquido"},
    "SE": {"ir_min": 0.0, "ir_max": 0.52, "contribuicao_social": 0.314, "regime_especial": "Nenhum", "observacao": "Imposto municipal somado ao nacional"},
    "DK": {"ir_min": 0.0, "ir_max": 0.558, "contribuicao_social": 0.08, "regime_especial": "Topskat para rendas muito elevadas", "observacao": "Maior carga tributária da União Europeia"},
    "AT": {"ir_min": 0.0, "ir_max": 0.55, "contribuicao_social": 0.181, "regime_especial": "Nenhum", "observacao": "Imposto progressivo organizado em seis faixas"},
    "BE": {"ir_min": 0.25, "ir_max": 0.50, "contribuicao_social": 0.13, "regime_especial": "Nenhum", "observacao": "Cotização elevada para empregados"},
    "FI": {"ir_min": 0.0, "ir_max": 0.564, "contribuicao_social": 0.0, "regime_especial": "Progressivo municipal + estadual", "observacao": "Sem contribuição social do empregado"},
    "IT": {"ir_min": 0.23, "ir_max": 0.43, "contribuicao_social": 0.0919, "regime_especial": "IRAP sobre renda autônoma", "observacao": "Adicionais regionais aplicáveis"},
    "GR": {"ir_min": 0.09, "ir_max": 0.44, "contribuicao_social": 0.14, "regime_especial": "Contribuição de solidariedade para altas rendas", "observacao": "Reforma de 2023 ampliou faixas de isenção"},
    "HR": {"ir_min": 0.0, "ir_max": 0.35, "contribuicao_social": 0.18, "regime_especial": "Nenhum", "observacao": "Carga total inferior à média da União Europeia"},
    "EE": {"ir_min": 0.0, "ir_max": 0.22, "contribuicao_social": 0.33, "regime_especial": "Contribuição social a cargo do empregador", "observacao": "Imposto de renda baixo para o padrão europeu"},
    "LV": {"ir_min": 0.20, "ir_max": 0.31, "contribuicao_social": 0.34, "regime_especial": "Nenhum", "observacao": "Contribuição social integral a cargo do empregador"},
    "LT": {"ir_min": 0.15, "ir_max": 0.32, "contribuicao_social": 0.19, "regime_especial": "Nenhum", "observacao": "Carga social elevada sobre o empregador"},
}


def coletar_impostos(paises: list | None = None) -> list:
    paises = paises or PAISES_ALVO
    registros = []
    for pais in paises:
        dados = IMPOSTOS_POR_PAIS.get(pais)
        if not dados:
            continue
        registros.append({"pais": pais, "fonte": "taxation-customs.ec.europa.eu", **dados})
    caminho = salvar_json("impostos.json", registros)
    imprimir_resumo("impostos_bot", len(registros), caminho, "curado")
    return registros


if __name__ == "__main__":
    coletar_impostos()