import requests

from config import HEADERS, TIMEOUT
from utils import salvar_json, imprimir_resumo

PORTAIS_BOLSAS = [
    ("Erasmus Mundus (Programa Erasmus+)", "https://erasmus-plus.ec.europa.eu/opportunities/erasmus-mundus-joint-masters", "Catálogo oficial de mestrados conjuntos com bolsa"),
    ("Catálogo EACEA Erasmus Mundus", "https://www.eacea.ec.europa.eu/scholarships/erasmus-mundus-catalogue_en", "Catálogo de programas e valor das bolsas"),
    ("FCT Portugal", "https://www.fct.pt/bolsas/", "Tabela de valores das bolsas de investigação"),
    ("Campus France", "https://www.campusfrance.org/en", "Bolsas do governo francês e bolsa Eiffel"),
    ("Nuffic Países Baixos", "https://www.nuffic.nl/en", "Holland Scholarship e Orange Knowledge Programme"),
    ("UKRI / Study UK Reino Unido", "https://www.ukri.org/what-we-offer/developing-people-and-skills/", "Bolsas e studentships do Reino Unido"),
    ("OeAD Áustria", "https://www.oead.at/en/", "Bolsas para estudantes internacionais na Áustria"),
    ("swissuniversities Suíça", "https://www.swissuniversities.ch/en/", "Bolsas de excelência e informação sobre bolsas na Suíça"),
    ("Fundación Carolina Espanha", "https://www.fundacioncarolina.es/", "Bolsas para latino-americanos na Espanha"),
    ("Education in Ireland", "https://www.educationinireland.com/en/", "Government of Ireland International Scholarships"),
    ("VLIR-UOS Bélgica", "https://www.vliruos.be/en/", "Bolsas de mestrado e doutorado"),
    ("FNR Luxemburgo", "https://www.fnr.lu/", "Financiamento de projetos e bolsas de pesquisa"),
    ("DAAD Alemanha", "https://www.daad.de/en/", "Bolsas de mestrado e doutorado na Alemanha"),
]

MODALIDADES_BOLSA = [
    {
        "modalidade": "Dedicação exclusiva",
        "descricao": "A bolsa exige dedicação integral ao programa: não é permitido manter vínculo empregatício fora da universidade. Atividades internas (monitoria, assistência de ensino) dependem de autorização do programa.",
        "exemplos": "Erasmus Mundus Joint Masters, DAAD, Bolsa Eiffel, Holland Scholarship, Swedish Institute, Government of Ireland",
        "permite_trabalho": "Não, apenas atividades internas autorizadas",
    },
    {
        "modalidade": "Flexível: projeto com empresa",
        "descricao": "A bolsa ou o contrato de pesquisa é vinculado a um projeto em parceria com uma empresa: o estudante mantém rotina na universidade e na empresa, com plano de pesquisa aplicado.",
        "exemplos": "CIFRE (França), doutorado industrial (Alemanha e Áustria), projetos financiados pelo FNR em parceria com indústria (Luxemburgo)",
        "permite_trabalho": "Sim, na empresa parceira do projeto",
    },
    {
        "modalidade": "Flexível: permite trabalho paralelo",
        "descricao": "A bolsa convive com trabalho remunerado fora da universidade dentro dos limites do visto de estudante: horas semanais por país durante o período letivo e tempo integral nas férias escolares.",
        "exemplos": "Programas com visto de estudante em Portugal, Países Baixos, Irlanda, Bélgica e Áustria (limite de 16 a 20 horas por semana)",
        "permite_trabalho": "Sim, dentro do limite do visto de estudante",
    },
]

PROCESSO_GERAL = [
    "Escolher o programa e o país com base no idioma de ensino (inglês), no prazo de inscrição e no valor da bolsa (item 8.4).",
    "Confirmar que o programa aceita candidaturas de estrangeiros e reunir os documentos exigidos no edital (diploma, histórico, currículo, carta de motivação, cartas de recomendação e comprovante de idioma).",
    "Verificar o reconhecimento do diploma de graduação na rede ENIC-NARIC quando exigido pelo programa ou pelo visto.",
    "Candidatar-se à bolsa pelo portal da universidade ou do financiador (Erasmus Mundus, DAAD, FCT, Campus France, Nuffic), sempre dentro do prazo do edital.",
    "Quando a bolsa for vinculada a projeto com empresa, contatar antes o grupo de pesquisa e a empresa parceira (modalidade flexível).",
    "Após a carta de aceite, reunir a documentação do visto de estudante (comprovante de meios e seguro-saúde) e agendar o atendimento no consulado.",
    "Confirmar a matrícula e manter as condições da bolsa: dedicação, frequência e entrega de relatórios periódicos.",
]

REQUISITOS_GERAIS = [
    "Diploma de graduação (ou de mestrado, para doutorado) reconhecido, com histórico escolar e suplemento ao diploma quando disponível.",
    "Proficiência no idioma do curso: inglês (IELTS 6,5 ou TOEFL 90, em média) ou o idioma local quando o programa for ministrado nesse idioma.",
    "Currículo acadêmico, carta de motivação e, em muitos editais, cartas de recomendação.",
    "Comprovante de meios de subsistência e seguro-saúde internacional para o visto de estudante.",
    "Para bolsas de pesquisa (FCT, DAAD, doutorado): projeto de pesquisa e orientador confirmado.",
]

VISTO_ESTUDANTE = {
    "PT": "Visto de estudante (D2/D3); aceita estrangeiros",
    "ES": "Visto de estudio; aceita estrangeiros",
    "FR": "VLS-TS étudiant; aceita estrangeiros",
    "BE": "Visto de estudante; aceita estrangeiros",
    "NL": "Visto de estudante (MVV + residence permit); aceita estrangeiros",
    "LU": "Autorização de estadia de estudante; aceita estrangeiros",
    "DE": "Visto de estudante (Ausbildungs- ou Studierendenvisum); aceita estrangeiros",
    "AT": "Visto de estudante; aceita estrangeiros",
    "CH": "Autorização de residência de estudante; aceita estrangeiros",
    "IE": "Visto de estudante; aceita estrangeiros",
    "UK": "Student visa (patrocínio da universidade); aceita estrangeiros",
}

PROGRAMAS_POS = [
    {"pais": "PT", "cidade": "Lisboa", "universidade": "Universidade de Lisboa (IST)", "programa": "Mestrado em Engenharia Informática e Computação", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "€ 3.000 a € 7.000/ano (propina para internacionais)", "bolsa": "Bolsas internas da universidade e bolsas FCT para projetos de doutoramento", "valor_bolsa_2026": "bolsas internas conforme edital; FCT doutoramento a partir de € 2.118,65/mês (BIPD)", "duracao": "1 a 2 anos (mestrado); até 48 meses (doutorado)", "modalidade_bolsa": "Dedicação exclusiva", "permite_trabalho": "Sim, dentro do limite do visto de estudante", "fonte": "tecnico.ulisboa.pt", "url": "https://tecnico.ulisboa.pt/en/education/masters-programmes/"},
    {"pais": "PT", "cidade": "Porto", "universidade": "Universidade do Porto (FCUP)", "programa": "Mestrado em Bioinformática e Aplicações", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "€ 3.000 a € 4.500/ano (propina para internacionais)", "bolsa": "Bolsas de mérito da UP e bolsas de mobilidade internacionais", "valor_bolsa_2026": "isenção parcial ou integral da propina conforme edital", "duracao": "2 anos", "modalidade_bolsa": "Dedicação exclusiva", "permite_trabalho": "Sim, dentro do limite do visto de estudante", "fonte": "www.up.pt", "url": "https://www.up.pt/"},
    {"pais": "PT", "cidade": "Coimbra (interior)", "universidade": "Universidade de Coimbra", "programa": "Mestrado em Ciência de Dados / Biologia Computacional", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "€ 2.800 a € 5.000/ano (propina para internacionais)", "bolsa": "Bolsas da universidade e projetos FCT", "valor_bolsa_2026": "conforme edital (isenção parcial ou integral da propina)", "duracao": "2 anos", "modalidade_bolsa": "Dedicação exclusiva", "permite_trabalho": "Sim, dentro do limite do visto de estudante", "fonte": "www.uc.pt", "url": "https://www.uc.pt/en"},
    {"pais": "PT", "cidade": "Braga (interior)", "universidade": "Universidade do Minho", "programa": "Mestrado em Engenharia Biomédica e Engenharia Informática", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "€ 2.500 a € 4.500/ano (propina para internacionais)", "bolsa": "Bolsas de mérito da UMinho e projetos em parceria com empresas", "valor_bolsa_2026": "conforme edital (isenção parcial ou bolsa mensal)", "duracao": "2 anos", "modalidade_bolsa": "Flexível: permite trabalho paralelo", "permite_trabalho": "Sim, dentro do limite do visto de estudante", "fonte": "www.uminho.pt", "url": "https://www.uminho.pt/en"},
    {"pais": "PT", "cidade": "Aveiro (interior)", "universidade": "Universidade de Aveiro", "programa": "Mestrado em Bioinformática", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "€ 3.000 a € 4.200/ano (propina para internacionais)", "bolsa": "Bolsas de investigação da Universidade de Aveiro", "valor_bolsa_2026": "conforme edital (bolsa mensal em projetos de investigação)", "duracao": "2 anos", "modalidade_bolsa": "Flexível: projeto com empresa", "permite_trabalho": "Sim, na empresa parceira do projeto", "fonte": "www.ua.pt", "url": "https://www.ua.pt/en"},
    {"pais": "ES", "cidade": "Valência (interior)", "universidade": "Universitat de València", "programa": "Máster Universitario en Bioinformática", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "€ 2.700 a € 5.000/ano (pública valenciana)", "bolsa": "Becas Fundación Carolina e bolsas próprias da universidade", "valor_bolsa_2026": "Fundación Carolina: € 600 a € 900/mês mais isenção parcial ou integral da matrícula", "duracao": "conforme edital", "modalidade_bolsa": "Dedicação exclusiva", "permite_trabalho": "Atividades internas autorizadas", "fonte": "www.uv.es", "url": "https://www.uv.es/uvweb/universidad/en/"},
    {"pais": "ES", "cidade": "Salamanca (interior)", "universidade": "Universidad de Salamanca", "programa": "Máster en Inteligencia Artificial y Bioinformática", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "€ 2.500 a € 4.000/ano (pública castelhana)", "bolsa": "Becas MEC y Fundación Carolina", "valor_bolsa_2026": "conforme edital (bolsa mensal e isenção parcial da matrícula)", "duracao": "1 a 2 anos", "modalidade_bolsa": "Dedicação exclusiva", "permite_trabalho": "Atividades internas autorizadas", "fonte": "www.usal.es", "url": "https://www.usal.es/"},
    {"pais": "ES", "cidade": "Barcelona", "universidade": "Universitat de Barcelona", "programa": "Máster en Bioinformática y Estadística Genómica", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "€ 2.700 a € 5.000/ano (pública catalã)", "bolsa": "Bolsas da universidade e projetos em parceria com o IBEC", "valor_bolsa_2026": "conforme edital (isenção parcial ou bolsa mensal)", "duracao": "2 anos", "modalidade_bolsa": "Flexível: projeto com empresa", "permite_trabalho": "Sim, na empresa parceira do projeto", "fonte": "www.ub.edu", "url": "https://web.ub.edu/en/"},
    {"pais": "ES", "cidade": "Granada (interior)", "universidade": "Universidad de Granada", "programa": "Máster en Biotecnología Avanzada", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "€ 2.200 a € 4.000/ano (pública andaluza)", "bolsa": "Becas da universidade e projetos de investigação", "valor_bolsa_2026": "conforme edital (bolsa mensal em projetos)", "duracao": "1 ano", "modalidade_bolsa": "Dedicação exclusiva", "permite_trabalho": "Atividades internas autorizadas", "fonte": "www.ugr.es", "url": "https://www.ugr.es/en/"},
    {"pais": "FR", "cidade": "Grenoble (interior)", "universidade": "Université Grenoble Alpes", "programa": "Master 2 Computer Science / Bioinformatics", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "€ 243 (taxa nacional) + CVEC € 100", "bolsa": "Bolsa Eiffel (Campus France), bolsas regionais e doutorado CIFRE com empresa", "valor_bolsa_2026": "Eiffel mestrado: € 1.181/mês mais passagem aérea; CIFRE doutorado: contrato de trabalho com salário de empresa", "duracao": "12 meses (mestrado); até 36 meses (CIFRE)", "modalidade_bolsa": "Flexível: projeto com empresa", "permite_trabalho": "Sim, na empresa parceira do projeto (CIFRE)", "fonte": "www.univ-grenoble-alpes.fr", "url": "https://www.univ-grenoble-alpes.fr/en/"},
    {"pais": "FR", "cidade": "Lyon", "universidade": "Université de Lyon (UCB Lyon 1)", "programa": "Master Bioinformatique et Informatique", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "€ 243 (taxa nacional) + CVEC € 100", "bolsa": "Bolsa Eiffel e bolsas da região Auvergne-Rhône-Alpes", "valor_bolsa_2026": "Eiffel mestrado: € 1.181/mês", "duracao": "12 a 24 meses", "modalidade_bolsa": "Dedicação exclusiva", "permite_trabalho": "Sim, até 964 horas/ano pelo visto de estudante", "fonte": "www.universite-lyon.fr", "url": "https://www.universite-lyon.fr/en/"},
    {"pais": "FR", "cidade": "Toulouse (interior)", "universidade": "Université Toulouse III Paul Sabatier", "programa": "Master Bioinformatique", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "€ 243 (taxa nacional) + CVEC € 100", "bolsa": "Bolsas da universidade e projetos em parceria com o setor aeroespacial", "valor_bolsa_2026": "conforme edital (bolsa mensal em projetos)", "duracao": "2 anos", "modalidade_bolsa": "Flexível: projeto com empresa", "permite_trabalho": "Sim, na empresa parceira do projeto", "fonte": "www.univ-tlse3.fr", "url": "https://www.univ-tlse3.fr/"},
    {"pais": "BE", "cidade": "Lovaina (interior)", "universidade": "KU Leuven", "programa": "M.Sc. Bioinformatics / Computer Science", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "€ 6.000/ano (propina para não-UE)", "bolsa": "Bolsas VLIR-UOS e bolsas próprias da KU Leuven", "valor_bolsa_2026": "VLIR-UOS: cobertura de mensalidade mais subsídio mensal", "duracao": "1 a 2 anos", "modalidade_bolsa": "Dedicação exclusiva", "permite_trabalho": "Sim, até 20h/semana com permissão de trabalho", "fonte": "www.kuleuven.be", "url": "https://www.kuleuven.be/en/"},
    {"pais": "BE", "cidade": "Gante (interior)", "universidade": "Ghent University", "programa": "M.Sc. Bioinformatics / Computer Science", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "€ 6.000/ano (propina para não-UE)", "bolsa": "Bolsas da universidade e projetos financiados pelo FWO", "valor_bolsa_2026": "conforme edital (projetos de pesquisa com subsídio mensal)", "duracao": "2 anos", "modalidade_bolsa": "Flexível: projeto com empresa", "permite_trabalho": "Sim, na empresa parceira do projeto", "fonte": "www.ugent.be", "url": "https://www.ugent.be/en"},
    {"pais": "NL", "cidade": "Eindhoven (interior)", "universidade": "TU Eindhoven", "programa": "M.Sc. Data Science / Computer Systems Engineering", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "€ 18.000 a € 22.000/ano (propina para não-UE)", "bolsa": "Holland Scholarship (Nuffic) e bolsas da TU/e", "valor_bolsa_2026": "Holland Scholarship: € 5.000 no primeiro ano", "duracao": "2 anos", "modalidade_bolsa": "Dedicação exclusiva", "permite_trabalho": "Sim, até 16h/semana pelo visto de estudante", "fonte": "www.tue.nl", "url": "https://www.tue.nl/en/"},
    {"pais": "NL", "cidade": "Enschede (interior)", "universidade": "University of Twente", "programa": "M.Sc. Computer Science / Biomedical Engineering", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "€ 16.000 a € 20.000/ano (propina para não-UE)", "bolsa": "Bolsas da universidade e University of Twente Scholarship", "valor_bolsa_2026": "conforme edital (redução parcial ou integral da propina)", "duracao": "2 anos", "modalidade_bolsa": "Dedicação exclusiva", "permite_trabalho": "Sim, até 16h/semana pelo visto de estudante", "fonte": "www.utwente.nl", "url": "https://www.utwente.nl/en/"},
    {"pais": "NL", "cidade": "Leida (interior)", "universidade": "Leiden University", "programa": "M.Sc. Bioinformatics / Computer Science", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "€ 18.000/ano (propina para não-UE)", "bolsa": "Holland Scholarship e bolsas Leiden University Medical Center", "valor_bolsa_2026": "Holland Scholarship: € 5.000 no primeiro ano", "duracao": "2 anos", "modalidade_bolsa": "Dedicação exclusiva", "permite_trabalho": "Sim, até 16h/semana pelo visto de estudante", "fonte": "www.universiteitleiden.nl", "url": "https://www.universiteitleiden.nl/en"},
    {"pais": "NL", "cidade": "Groningen (interior)", "universidade": "University of Groningen", "programa": "M.Sc. Computing Science", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "€ 17.000/ano (propina para não-UE)", "bolsa": "Bolsas da universidade e bolsas de pesquisa", "valor_bolsa_2026": "conforme edital (bolsa parcial ou total)", "duracao": "1 a 2 anos", "modalidade_bolsa": "Flexível: permite trabalho paralelo", "permite_trabalho": "Sim, até 16h/semana pelo visto de estudante", "fonte": "www.rug.nl", "url": "https://www.rug.nl/"},
    {"pais": "LU", "cidade": "Luxemburgo", "universidade": "University of Luxembourg (campus de Belval)", "programa": "M.Sc. in Computer Science / Life Sciences", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "isenção de propina em programas de pesquisa financiados", "bolsa": "Bolsas de pesquisa da universidade e projetos financiados pelo FNR", "valor_bolsa_2026": "contrato de bolsista com subsídio mensal conforme projeto FNR", "duracao": "2 anos (mestrado); até 36 meses (doutorado)", "modalidade_bolsa": "Flexível: projeto com empresa", "permite_trabalho": "Sim, na empresa parceira do projeto", "fonte": "www.uni.lu", "url": "https://www.uni.lu/en/"},
    {"pais": "DE", "cidade": "Munique", "universidade": "TU Munich (TUM)", "programa": "M.Sc. Informatics / Bioinformatics", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "sem propina (pública); taxa semestral aprox. € 150", "bolsa": "Deutschlandstipendium, bolsas DAAD e doutorado industrial com empresas", "valor_bolsa_2026": "Deutschlandstipendium: € 300/mês; DAAD mestrado a partir de € 934/mês; doutorado industrial: salário da empresa", "duracao": "2 anos (mestrado); até 48 meses (doutorado)", "modalidade_bolsa": "Flexível: projeto com empresa", "permite_trabalho": "Sim, na empresa parceira do projeto (doutorado industrial)", "fonte": "www.tum.de", "url": "https://www.tum.de/en/"},
    {"pais": "DE", "cidade": "Aachen (interior)", "universidade": "RWTH Aachen", "programa": "M.Sc. Data Science / Life Science Informatics", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "sem propina (pública); taxa semestral aprox. € 320", "bolsa": "Bolsas RWTH e bolsas DAAD", "valor_bolsa_2026": "conforme edital (bolsa mensal a partir de € 934/mês no DAAD)", "duracao": "2 anos", "modalidade_bolsa": "Dedicação exclusiva", "permite_trabalho": "Sim, até 120 dias/ano em período integral pelo visto de estudante", "fonte": "www.rwth-aachen.de", "url": "https://www.rwth-aachen.de/en/"},
    {"pais": "DE", "cidade": "Heidelberg (interior)", "universidade": "Universität Heidelberg", "programa": "M.Sc. Bioinformatics / Scientific Computing", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "sem propina (pública); taxa semestral aprox. € 170", "bolsa": "Bolsas da universidade e da Fundação Alemã de Pesquisa (DFG)", "valor_bolsa_2026": "conforme edital (bolsa mensal em grupos de pesquisa)", "duracao": "2 anos", "modalidade_bolsa": "Flexível: projeto com empresa", "permite_trabalho": "Sim, na empresa parceira do projeto", "fonte": "www.uni-heidelberg.de", "url": "https://www.uni-heidelberg.de/en"},
    {"pais": "DE", "cidade": "Karlsruhe (interior)", "universidade": "KIT Karlsruhe Institute of Technology", "programa": "M.Sc. Informatics / Bioengineering", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "sem propina (pública); taxa semestral aprox. € 190", "bolsa": "Bolsas KIT e projetos em parceria com a indústria", "valor_bolsa_2026": "conforme edital (bolsa mensal em projetos aplicados)", "duracao": "2 anos", "modalidade_bolsa": "Flexível: projeto com empresa", "permite_trabalho": "Sim, na empresa parceira do projeto", "fonte": "www.kit.edu", "url": "https://www.kit.edu/english/"},
    {"pais": "DE", "cidade": "Bona (interior)", "universidade": "Universität Bonn", "programa": "M.Sc. Life Science Informatics", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "sem propina (pública); taxa semestral aprox. € 330", "bolsa": "Bolsas da universidade e projetos financiados pelo B-IT", "valor_bolsa_2026": "conforme edital (bolsa mensal em projetos)", "duracao": "2 anos", "modalidade_bolsa": "Dedicação exclusiva", "permite_trabalho": "Sim, até 120 dias/ano pelo visto de estudante", "fonte": "www.uni-bonn.de", "url": "https://www.uni-bonn.de/en"},
    {"pais": "DE", "cidade": "Estugarda (interior)", "universidade": "Universität Stuttgart", "programa": "M.Sc. Computer Science / Simulation Technology", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "sem propina (pública); taxa semestral aprox. € 190", "bolsa": "Bolsas da universidade e doutorado industrial com o setor automotivo", "valor_bolsa_2026": "conforme edital; doutorado industrial com salário de empresa", "duracao": "2 anos (mestrado); até 42 meses (doutorado)", "modalidade_bolsa": "Flexível: projeto com empresa", "permite_trabalho": "Sim, na empresa parceira do projeto", "fonte": "www.uni-stuttgart.de", "url": "https://www.uni-stuttgart.de/en/"},
    {"pais": "AT", "cidade": "Viena", "universidade": "TU Wien", "programa": "M.Sc. Medical Informatics / Computer Science", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "€ 1.500/ano (propina para não-UE) mais taxa semestral", "bolsa": "Bolsas OeAD e bolsas da TU Wien", "valor_bolsa_2026": "conforme edital (até € 1.000/mês em bolsas OeAD)", "duracao": "2 anos", "modalidade_bolsa": "Dedicação exclusiva", "permite_trabalho": "Sim, até 20h/semana com permissão do AMS", "fonte": "www.tuwien.at", "url": "https://www.tuwien.at/en/"},
    {"pais": "AT", "cidade": "Graz (interior)", "universidade": "Universität Graz", "programa": "M.Sc. Bioinformatics", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "€ 1.500/ano (propina para não-UE) mais taxa semestral", "bolsa": "Bolsas OeAD e projetos da universidade", "valor_bolsa_2026": "conforme edital (bolsa mensal em projetos)", "duracao": "2 anos", "modalidade_bolsa": "Flexível: projeto com empresa", "permite_trabalho": "Sim, na empresa parceira do projeto", "fonte": "www.uni-graz.at", "url": "https://www.uni-graz.at/en/"},
    {"pais": "AT", "cidade": "Innsbruck (interior)", "universidade": "Universität Innsbruck", "programa": "M.Sc. Molecular Biosciences / Informatik", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "€ 1.500/ano (propina para não-UE) mais taxa semestral", "bolsa": "Bolsas OeAD e projetos de pesquisa da universidade", "valor_bolsa_2026": "conforme edital (bolsa mensal em projetos)", "duracao": "2 anos", "modalidade_bolsa": "Dedicação exclusiva", "permite_trabalho": "Sim, até 20h/semana com permissão do AMS", "fonte": "www.uibk.ac.at", "url": "https://www.uibk.ac.at/en/"},
    {"pais": "CH", "cidade": "Zurique", "universidade": "ETH Zürich", "programa": "M.Sc. Computer Science / Health Sciences and Technology", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "CHF 730/semestre (taxa universitária)", "bolsa": "ETH Excellence Scholarship e doutorado com salário", "valor_bolsa_2026": "ETH Excellence Scholarship: CHF 12.000/ano; doutorado: aprox. CHF 50.000/ano como salário", "duracao": "1,5 a 2 anos (mestrado); até 48 meses (doutorado)", "modalidade_bolsa": "Flexível: projeto com empresa", "permite_trabalho": "Sim, em projetos aplicados com empresas parceiras", "fonte": "ethz.ch", "url": "https://ethz.ch/en.html"},
    {"pais": "CH", "cidade": "Lausanne", "universidade": "EPFL", "programa": "M.Sc. Computer Science / Life Sciences Engineering", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "CHF 730/semestre (taxa universitária)", "bolsa": "EPFL Excellence Fellowship e projetos industriais", "valor_bolsa_2026": "conforme edital (subsídio e isenção parcial de taxas)", "duracao": "2 anos", "modalidade_bolsa": "Flexível: projeto com empresa", "permite_trabalho": "Sim, em projetos industriais do laboratório", "fonte": "www.epfl.ch", "url": "https://www.epfl.ch/en/"},
    {"pais": "CH", "cidade": "Basileia", "universidade": "Universität Basel", "programa": "M.Sc. Computational Biology", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "CHF 850/semestre (taxa universitária)", "bolsa": "Bolsas da universidade e projetos do Swiss Institute of Bioinformatics", "valor_bolsa_2026": "conforme edital (bolsa mensal em projetos)", "duracao": "2 anos", "modalidade_bolsa": "Flexível: permite trabalho paralelo", "permite_trabalho": "Sim, até 15h/semana pela autorização de estudante", "fonte": "www.unibas.ch", "url": "https://www.unibas.ch/en/"},
    {"pais": "IE", "cidade": "Dublin", "universidade": "Trinity College Dublin e University College Dublin", "programa": "M.Sc. Computer Science / Bioinformatics", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "€ 20.000 a € 28.000/ano (propina para não-UE)", "bolsa": "Government of Ireland International Education Scholarship", "valor_bolsa_2026": "€ 10.000 de subsídio anual mais isenção da propina (1 ano)", "duracao": "1 ano", "modalidade_bolsa": "Dedicação exclusiva", "permite_trabalho": "Sim, até 20h/semana pelo visto de estudante", "fonte": "www.educationinireland.com", "url": "https://www.educationinireland.com/en/"},
    {"pais": "IE", "cidade": "Galway (interior)", "universidade": "University of Galway", "programa": "M.Sc. Computer Science (Data Analytics) / Biomedical Science", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "€ 17.000 a € 24.000/ano (propina para não-UE)", "bolsa": "Bolsas da universidade e projetos de pesquisa financiados pelo Irish Research Council", "valor_bolsa_2026": "conforme edital (bolsa anual em projetos)", "duracao": "1 ano", "modalidade_bolsa": "Flexível: projeto com empresa", "permite_trabalho": "Sim, na empresa parceira do projeto", "fonte": "www.universityofgalway.ie", "url": "https://www.universityofgalway.ie/"},
    {"pais": "IE", "cidade": "Cork (interior)", "universidade": "University College Cork", "programa": "M.Sc. Bioinformatics / Computer Science", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "€ 16.000 a € 22.000/ano (propina para não-UE)", "bolsa": "Bolsas da universidade e projetos em parceria com o setor farmacêutico", "valor_bolsa_2026": "conforme edital (bolsa anual em projetos)", "duracao": "1 ano", "modalidade_bolsa": "Flexível: permite trabalho paralelo", "permite_trabalho": "Sim, até 20h/semana pelo visto de estudante", "fonte": "www.ucc.ie", "url": "https://www.ucc.ie/en/"},
    {"pais": "UK", "cidade": "Londres", "universidade": "Imperial College London e University College London", "programa": "M.Sc. Computer Science / Bioinformatics", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "£ 15.000 a £ 35.000/ano (propina para não-UE)", "bolsa": "Bolsas de mérito departamentais, Chevening e bolsas das faculdades", "valor_bolsa_2026": "conforme edital (até cobertura integral da propina mais subsídio de manutenção)", "duracao": "1 ano", "modalidade_bolsa": "Dedicação exclusiva", "permite_trabalho": "Limitado pelo visto de estudante (Student visa)", "fonte": "www.imperial.ac.uk", "url": "https://www.imperial.ac.uk/study/apply/postgraduate-taught/"},
    {"pais": "UK", "cidade": "Edimburgo", "universidade": "University of Edinburgh", "programa": "M.Sc. Artificial Intelligence / Bioinformatics", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "£ 12.000 a £ 35.000/ano (propina para não-UE)", "bolsa": "Bolsas de mérito escola de informática e projetos de pesquisa", "valor_bolsa_2026": "conforme edital (redução parcial ou integral da propina)", "duracao": "1 ano", "modalidade_bolsa": "Dedicação exclusiva", "permite_trabalho": "Limitado pelo visto de estudante (Student visa)", "fonte": "www.ed.ac.uk", "url": "https://www.ed.ac.uk/studying/postgraduate/degrees/index.php"},
    {"pais": "UK", "cidade": "Manchester (interior)", "universidade": "University of Manchester", "programa": "M.Sc. Advanced Computer Science / Bioinformatics", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "£ 12.000 a £ 28.000/ano (propina para não-UE)", "bolsa": "Bolsas de mérito da universidade e Chevening", "valor_bolsa_2026": "conforme edital (bolsa parcial ou integral)", "duracao": "1 ano", "modalidade_bolsa": "Dedicação exclusiva", "permite_trabalho": "Limitado pelo visto de estudante (Student visa)", "fonte": "www.manchester.ac.uk", "url": "https://www.manchester.ac.uk/study/masters/"},
    {"pais": "UK", "cidade": "Glasgow", "universidade": "University of Glasgow", "programa": "M.Sc. Data Science / Biotechnology", "nivel": "Mestrado", "aceita_estrangeiros": "Sim", "mensalidade": "£ 12.000 a £ 28.000/ano (propina para não-UE)", "bolsa": "Bolsas da universidade e GREAT Scholarships", "valor_bolsa_2026": "GREAT: £ 10.000 de redução da propina", "duracao": "1 ano", "modalidade_bolsa": "Dedicação exclusiva", "permite_trabalho": "Limitado pelo visto de estudante (Student visa)", "fonte": "www.gla.ac.uk", "url": "https://www.gla.ac.uk/postgraduate/"},
]


def _testar_portais() -> list:
    resultados = []
    for nome, url, obs in PORTAIS_BOLSAS:
        try:
            r = requests.get(url, headers=HEADERS, timeout=TIMEOUT, allow_redirects=True)
            resultados.append(
                {
                    "fonte": nome,
                    "url": url,
                    "observacao": obs,
                    "status_http": r.status_code,
                    "acessivel": r.status_code == 200,
                }
            )
        except Exception as e:
            resultados.append(
                {
                    "fonte": nome,
                    "url": url,
                    "observacao": obs,
                    "status_http": str(e)[:60],
                    "acessivel": False,
                }
            )
    return resultados


def coletar_bolsas_pos() -> dict:
    portais = _testar_portais()
    programas = []
    for p in PROGRAMAS_POS:
        registro = dict(p)
        registro["aceita_estrangeiros"] = p.get("aceita_estrangeiros", "Sim")
        registro["visto_academico"] = VISTO_ESTUDANTE.get(p["pais"], "Visto de estudante")
        registro["como_concorrer"] = "Candidatura online no portal da universidade dentro do prazo do edital; enviar diploma, histórico, currículo, carta de motivação e comprovante de idioma (ver item 8.7)."
        registro["requisitos"] = REQUISITOS_GERAIS
        registro["ano_referencia"] = 2026
        registro["fonte_declarada"] = p.get("fonte", "")
        programas.append(registro)

    dados = {
        "ano_referencia": 2026,
        "portais_testados": portais,
        "programas": programas,
        "modalidades": MODALIDADES_BOLSA,
        "processo_geral": PROCESSO_GERAL,
        "requisitos_gerais": REQUISITOS_GERAIS,
    }
    caminho = salvar_json("bolsas_pos.json", dados)
    imprimir_resumo("bolsas_pos_bot", len(programas), caminho, "online + base de referência")
    return dados


if __name__ == "__main__":
    coletar_bolsas_pos()