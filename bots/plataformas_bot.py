from utils import salvar_json, imprimir_resumo

PLATAFORMAS = [
    {"nome": "EURES", "url": "https://europa.eu/eures", "tipo": "oficial_ue", "areas": ["TI", "Biotecnologia", "Saude"], "filtro_visto": True, "observacao": "Portal oficial europeu; vagas elegíveis ao Blue Card"},
    {"nome": "EuroJobs", "url": "https://eurojobs.eu", "tipo": "privado_ue", "areas": ["TI", "Saude"], "filtro_visto": False, "observacao": "Foco em vagas qualificadas no continente europeu"},
    {"nome": "LinkedIn Jobs", "url": "https://linkedin.com/jobs", "tipo": "privado_global", "areas": ["TI", "Biotecnologia", "Saude", "Dados"], "filtro_visto": True, "observacao": "Maior volume de vagas com 'visa sponsorship'"},
    {"nome": "Indeed", "url": "https://indeed.com", "tipo": "agregador", "areas": ["TI", "Saude"], "filtro_visto": False, "observacao": "Agregador com filtro por país e modalidade"},
    {"nome": "Glassdoor", "url": "https://glassdoor.com", "tipo": "agregador", "areas": ["TI", "Saude"], "filtro_visto": False, "observacao": "Referência de salários e avaliação de empresas"},
    {"nome": "StepStone", "url": "https://stepstone.com", "tipo": "privado_de", "areas": ["TI", "Biotecnologia"], "filtro_visto": True, "observacao": "Muito utilizado na Alemanha e na Áustria"},
    {"nome": "Nature Careers", "url": "https://www.nature.com/careers", "tipo": "privado_cientifico", "areas": ["Biotecnologia", "Pesquisa", "Saude"], "filtro_visto": True, "observacao": "Especializado em ciência e pesquisa (antes Nature Jobs)"},
    {"nome": "Adzuna", "url": "https://www.adzuna.com", "tipo": "agregador", "areas": ["TI", "Saude"], "filtro_visto": False, "observacao": "Dados de mercado e salários por cargo"},
    {"nome": "InfoJobs", "url": "https://infojobs.net", "tipo": "privado_es", "areas": ["TI", "Saude"], "filtro_visto": False, "observacao": "Principal portal de emprego da Espanha"},
    {"nome": "Arbetsförmedlingen", "url": "https://arbetsformedlingen.se", "tipo": "oficial_se", "areas": ["TI", "Saude"], "filtro_visto": False, "observacao": "Agência pública de emprego da Suécia"},
    {"nome": "Jobicy", "url": "https://jobicy.com", "tipo": "privado_global", "areas": ["TI", "Biotecnologia", "Saude", "Dados"], "filtro_visto": False, "observacao": "Vagas remotas com indicação de contratação internacional"},
    {"nome": "Remotive", "url": "https://remotive.com", "tipo": "privado_global", "areas": ["TI", "Dados"], "filtro_visto": False, "observacao": "Vagas remotas com filtro por categoria e país"},
    {"nome": "Himalayas", "url": "https://himalayas.app", "tipo": "privado_global", "areas": ["TI", "Dados"], "filtro_visto": False, "observacao": "Vagas remotas com restrição de país; filtre por Europa"},
    {"nome": "Arbeitnow", "url": "https://www.arbeitnow.com", "tipo": "privado_de", "areas": ["TI"], "filtro_visto": False, "observacao": "Vagas de tecnologia na Alemanha, com tipo de contrato e cidade"},
    {"nome": "We Work Remotely", "url": "https://weworkremotely.com", "tipo": "privado_global", "areas": ["TI"], "filtro_visto": False, "observacao": "Vagas remotas de programação com categoria e região"},
]

PALAVRAS_CHAVE = {
    "Ciencia da Computacao": ["EU Blue Card", "Highly Skilled Migrant", "Work permit sponsorship", "Visa sponsorship", "Software Engineer"],
    "Biotecnologia": ["EU Blue Card", "Food Scientist", "Microbiologia", "Microbiology", "Quality Control (QC)", "Food Quality", "HACCP", "Engenheiro de Alimentos", "Food Process Engineer"],
}


def coletar_plataformas() -> list:
    caminho = salvar_json("plataformas.json", PLATAFORMAS)
    imprimir_resumo("plataformas_bot", len(PLATAFORMAS), caminho, "curado")
    return PLATAFORMAS


def coletar_palavras_chave() -> list:
    registros = [
        {"area": area, "termos": termos} for area, termos in PALAVRAS_CHAVE.items()
    ]
    caminho = salvar_json("palavras_chave.json", registros)
    imprimir_resumo("plataformas_bot[keywords]", len(registros), caminho, "curado")
    return registros


if __name__ == "__main__":
    coletar_plataformas()
    coletar_palavras_chave()