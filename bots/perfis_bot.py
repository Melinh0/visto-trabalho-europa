from utils import salvar_json, carregar_json, imprimir_resumo

PERFIS = {
    "Ciencia da Computacao": {
        "descricao": "Profissional de desenvolvimento e engenharia de software, dados, inteligência artificial ou plataformas digitais.",
        "skills_tecnicas": ["Python", "Java", "Go", "TypeScript", "SQL", "Cloud (AWS/GCP/Azure)", "Docker", "Kubernetes", "Machine Learning", "System Design"],
        "skills_comportamentais": ["Comunicação em inglês", "Trabalho remoto", "Ownership", "Scrum"],
        "certificacoes_recomendadas": ["AWS Certified Solutions Architect", "CKA (Kubernetes)", "Google Cloud Professional", "IELTS 7.0+ / TOEFL 95+"],
        "cargos_alvo": ["Desenvolvedor Full-Stack", "Engenheiro de Dados", "Machine Learning Engineer", "DevOps / SRE", "Engenheiro de Segurança", "Engenheiro de Plataforma"],
        "paises_prioritarios": ["NL", "DE", "IE", "PT", "SE"],
        "salario_alvo_eur_mes": 4000,
    },
    "Biotecnologia": {
        "descricao": "Profissional de pesquisa, análise ou produção em ciências biológicas, bioinformática e processos biotecnológicos.",
        "skills_tecnicas": ["PCR/qPCR", "Cromatografia", "Cultura celular", "Anotação genômica", "Python/R para bioinformática", "GLP/GMP/GCP", "Análise de dados clínicos"],
        "skills_comportamentais": ["Inglês científico", "Documentação rigorosa", "Trabalho em equipe multidisciplinar"],
        "certificacoes_recomendadas": ["ENIC-NARIC", "Good Laboratory Practice (GLP)", "Good Manufacturing Practice (GMP)", "IELTS 6.5+"],
        "cargos_alvo": ["Técnico de Biotecnologia", "Analista de Qualidade (QC)", "Bioinformático", "Cientista de Dados Clínicos", "Engenheiro de Bioprocessos"],
        "paises_prioritarios": ["DE", "NL", "FR", "SE"],
        "salario_alvo_eur_mes": 3500,
    },
    "Interseccao": {
        "descricao": "Profissional que combina desenvolvimento de software com conhecimento biológico — atuação em bioinformática, HealthTech e dados clínicos.",
        "skills_tecnicas": ["Python/R", "Pipelines de análise genômica", "Nextflow/Snakemake", "SQL/NoSQL", "Cloud", "Visualização de dados científicos"],
        "skills_comportamentais": ["Comunicação entre times técnicos e científicos", "Inglês técnico e científico"],
        "certificacoes_recomendadas": ["ENIC-NARIC", "Cloud fundamentals", "Curso de bioinformática (Galaxy/EMBL-EBI)"],
        "cargos_alvo": ["Bioinformático", "Engenheiro de Software para Saúde", "Cientista de Dados Clínicos", "Machine Learning Engineer aplicado à biologia"],
        "paises_prioritarios": ["DE", "NL", "FR", "IE"],
        "salario_alvo_eur_mes": 4500,
    },
}

EMPRESAS_ALVO = {
    "Indústria farmacêutica": ["Roche", "Novartis", "Sanofi", "Bayer", "AstraZeneca", "Novo Nordisk", "GSK", "Pfizer", "Merck (MSD)", "AbbVie", "Janssen", "Biogen", "Amgen"],
    "Diagnóstico e instrumentos": ["Siemens Healthineers", "Thermo Fisher Scientific", "Danaher (Cytiva)", "Illumina", "Agilent Technologies"],
    "HealthTech / IA em saúde": ["Philips Healthcare", "Medtronic", "DeepMind", "Insilico Medicine", "BenevolentAI", "Owkin"],
    "Investigação científica": ["EMBL (Heidelberg)", "Francis Crick Institute (Londres)", "Max Planck Society", "Institut Pasteur", "Champalimaud Foundation (Lisboa)", "SciLifeLab (Suécia)"],
}


def analisar_adequacao(pais: str, perfil: str) -> dict:
    p = PERFIS.get(perfil, {})
    prioridade = p.get("paises_prioritarios", [])
    return {
        "pais": pais,
        "perfil": perfil,
        "prioritario": pais in prioridade,
        "score": 3 if pais in prioridade else 1,
    }


def coletar_perfis() -> list:
    registros = []
    for nome, dados in PERFIS.items():
        registros.append({"perfil": nome, **dados})
    caminho = salvar_json("perfis.json", registros)
    imprimir_resumo("perfis_bot", len(registros), caminho, "curado")
    return registros


def coletar_empresas() -> list:
    registros = [
        {"setor": setor, "empresas": empresas}
        for setor, empresas in EMPRESAS_ALVO.items()
    ]
    caminho = salvar_json("empresas_alvo.json", registros)
    imprimir_resumo("perfis_bot[empresas]", len(registros), caminho, "curado")
    return registros


def calcular_adequacao_por_pais() -> list:
    vagas = carregar_json("vagas_consolidadas.json")
    contagem = {}
    for v in vagas:
        perfil = v.get("perfil", "Outros")
        pais = v.get("pais", "?")
        chave = (pais, perfil)
        contagem[chave] = contagem.get(chave, 0) + 1

    registros = [
        {"pais": pais, "perfil": perfil, "vagas_coletadas": total, **analisar_adequacao(pais, perfil)}
        for (pais, perfil), total in contagem.items()
    ]
    registros.sort(key=lambda r: (-r["vagas_coletadas"], r["pais"]))
    caminho = salvar_json("adequacao_pais_perfil.json", registros)
    imprimir_resumo("perfis_bot[adequacao]", len(registros), caminho, "calculado")
    return registros


if __name__ == "__main__":
    coletar_perfis()
    coletar_empresas()
    calcular_adequacao_por_pais()