from utils import salvar_json, imprimir_resumo

FORMACOES = [
    {
        "formacao": "Ciencia da Computacao",
        "curso_brasil": "Bacharelado em Ciência da Computação (ou Engenharia de Software/Computação)",
        "nivel": "Graduação (Bacharelado)",
        "duracao_media_brasil": "4 a 5 anos",
        "areas_atuacao": [
            "Desenvolvimento de software",
            "Engenharia de dados",
            "Inteligência artificial",
            "Infraestrutura e cloud",
            "Segurança da informação",
            "Produtos digitais",
        ],
        "profissao_regulamentada_ue": "Não — a área de TI não é profissão regulamentada na UE; o diploma comprova a formação superior exigida pelo visto",
        "reconhecimento_diploma": "Declaração de equivalência emitida pela rede ENIC-NARIC do país de destino (ex.: anabin/ZAB na Alemanha, DGES em Portugal)",
        "uso_no_visto": "EU Blue Card: aceita diploma de ensino superior reconhecido; para profissões não regulamentadas, 3 anos de experiência na área podem substituir o diploma",
        "documentos": ["Diploma", "Histórico escolar", "Ementas das disciplinas", "Tradução juramentada"],
        "fonte": "Rede ENIC-NARIC (enic-naric.net); Diretiva (UE) 2021/1883 (EU Blue Card); base de referência com fonte declarada",
    },
    {
        "formacao": "Biotecnologia",
        "curso_brasil": "Bacharelado em Biotecnologia (ou Biomedicina, Farmácia, Biologia, Engenharia de Alimentos com ênfase em microbiologia e qualidade)",
        "nivel": "Graduação (Bacharelado)",
        "duracao_media_brasil": "4 a 5 anos",
        "areas_atuacao": [
            "Microbiologia de alimentos",
            "Controle de qualidade (QC/QA)",
            "Segurança alimentar (HACCP)",
            "Bioprocessos e produção (fermentação)",
            "Pesquisa e desenvolvimento em alimentos",
            "Assuntos regulatórios de alimentos",
        ],
        "profissao_regulamentada_ue": "Em geral não — biotecnólogo não é profissão regulamentada na maioria dos países da UE; funções específicas de saúde exigem registro no conselho competente do país",
        "reconhecimento_diploma": "Declaração de equivalência pela rede ENIC-NARIC; alguns países exigem validação adicional para atuação em laboratórios (certificações GLP/GCP)",
        "uso_no_visto": "EU Blue Card: diploma de ensino superior reconhecido ou 3 anos de experiência na área",
        "documentos": [
            "Diploma",
            "Histórico escolar",
            "Ementas das disciplinas",
            "Tradução juramentada",
            "Certificados GLP/GMP quando aplicável à função",
        ],
        "fonte": "Rede ENIC-NARIC (enic-naric.net); Diretiva (UE) 2021/1883 (EU Blue Card); base de referência com fonte declarada",
    },
]


def coletar_formacoes() -> list:
    registros = [dict(f) for f in FORMACOES]
    caminho = salvar_json("formacoes.json", registros)
    imprimir_resumo("formacao_bot", len(registros), caminho, "curado")
    return registros


if __name__ == "__main__":
    coletar_formacoes()