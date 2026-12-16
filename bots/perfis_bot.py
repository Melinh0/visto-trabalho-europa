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
        "descricao": "Profissional de pesquisa, análise, controle de qualidade e produção na área de alimentos e biotecnologia, com foco em microbiologia, segurança alimentar e processos de fabricação.",
        "skills_tecnicas": ["Microbiologia analítica", "PCR/qPCR", "Cromatografia (HPLC/GC)", "Cultura celular", "Contagem microbiana", "HACCP e BPF (GMP)", "ISO 17025", "Controle de qualidade analítico", "Fermentação e bioprocessos"],
        "skills_comportamentais": ["Inglês técnico", "Documentação rigorosa (BPF)", "Trabalho em equipe multidisciplinar", "Atenção a detalhes analíticos"],
        "certificacoes_recomendadas": ["ENIC-NARIC", "Good Laboratory Practice (GLP)", "Good Manufacturing Practice (GMP)", "HACCP (Codex Alimentarius)", "IELTS 6.5+"],
        "cargos_alvo": ["Microbiologista de Alimentos", "Analista de Qualidade (QC)", "Especialista em Segurança Alimentar", "Engenheiro de Processos de Alimentos", "Engenheiro de Bioprocessos (Fermentação)"],
        "paises_prioritarios": ["DE", "NL", "FR", "SE", "DK", "IE"],
        "salario_alvo_eur_mes": 3500,
    },
}

EMPRESAS_ALVO = {
    "Alimentos, laticínios e bebidas": ["Nestlé", "Danone", "Lactalis", "Arla Foods", "FrieslandCampina", "Unilever", "Dr. Oetker", "Müller Group", "Kerry Group", "Glanbia", "Barry Callebaut", "Hero Group"],
    "Ingredientes e nutrição": ["DSM-Firmenich", "IFF (International Flavors & Fragrances)", "Givaudan", "Puratos", "Ajinomoto", "Cargill"],
    "Indústria farmacêutica": ["Roche", "Novartis", "Sanofi", "Bayer", "AstraZeneca", "Novo Nordisk", "GSK", "Pfizer", "Merck (MSD)", "Boehringer Ingelheim"],
    "Diagnóstico e instrumentos": ["Siemens Healthineers", "Thermo Fisher Scientific", "Danaher (Cytiva)", "Agilent Technologies"],
    "Investigação em alimentos e agricultura": ["Wageningen University & Research", "INRAE (França)", "Agroscope (Suíça)", "Teagasc (Irlanda)", "Aarhus University (Dinamarca)"],
    "Big tech com centros na Europa": ["Google", "Microsoft", "Amazon (AWS)", "Apple", "Meta", "IBM", "Oracle", "Salesforce"],
    "Software, consultoria e sistemas": ["SAP", "Siemens", "Atlassian", "JetBrains", "Thoughtworks", "Accenture", "Capgemini", "Infosys", "Tata Consultancy Services"],
    "Semicondutores e hardware": ["ASML", "ARM", "NXP Semiconductors", "Infineon Technologies", "STMicroelectronics", "Intel", "Nvidia", "AMD"],
    "Fintechs e serviços financeiros": ["Revolut", "Adyen", "Klarna", "N26", "Stripe", "Visa Europe", "Mastercard Europe"],
    "Pesquisa em computação": ["Fraunhofer-Gesellschaft (Alemanha)", "INRIA (França)", "CERN (Suíça/França)", "Max Planck Institute (Alemanha)", "Barcelona Supercomputing Center (Espanha)"],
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