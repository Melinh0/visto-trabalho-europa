import requests

from config import HEADERS, TIMEOUT
from utils import carregar_json, imprimir_resumo, salvar_json

SISTEMA_CREDITOS = [
    {"pais": "PT", "sistema": "Sistema de créditos ECTS", "unidade": "Crédito ECTS (1 crédito = 25 a 30 horas de trabalho do estudante)", "ano_integral": "60 ECTS", "graduacao": "180 ECTS (licenciatura, 3 anos) ou 240 ECTS (mestrado integrado)", "mestrado": "120 ECTS", "parcial": "30 ECTS por ano (tempo parcial regulamentado)", "carga_horaria_aula": "15 a 20 horas semanais de aula, complementadas por estudo autônomo e trabalhos", "fonte": "DGES", "url": "https://www.dges.gov.pt/"},
    {"pais": "ES", "sistema": "Sistema de créditos ECTS", "unidade": "Crédito ECTS (25 a 30 horas)", "ano_integral": "60 ECTS", "graduacao": "240 ECTS (grado, 4 anos)", "mestrado": "60 a 120 ECTS (máster, 1 ou 2 anos)", "parcial": "30 ECTS por ano", "carga_horaria_aula": "20 a 25 horas semanais no primeiro ano, com forte componente de laboratório e projeto", "fonte": "Universidades.gob.es", "url": "https://www.universidades.gob.es/"},
    {"pais": "FR", "sistema": "Sistema de créditos ECTS", "unidade": "Crédito ECTS (25 a 30 horas)", "ano_integral": "60 ECTS", "graduacao": "180 ECTS (licence, 3 anos)", "mestrado": "120 ECTS (master, 2 anos)", "parcial": "30 ECTS por ano (contrat d'études)", "carga_horaria_aula": "18 a 22 horas semanais de aula mais trabalho dirigido", "fonte": "Campus France", "url": "https://www.campusfrance.org/en"},
    {"pais": "DE", "sistema": "Sistema de créditos ECTS", "unidade": "Crédito ECTS (25 a 30 horas)", "ano_integral": "60 ECTS", "graduacao": "180 ECTS (Bachelor, 3 anos)", "mestrado": "90 a 120 ECTS (Master, 1,5 a 2 anos)", "parcial": "30 ECTS por ano", "carga_horaria_aula": "18 a 20 horas semanais de aula, com ampla carga de estudo autônomo e laboratório", "fonte": "Make it in Germany (BMWE)", "url": "https://www.make-it-in-germany.com/en/study-vocational-training/studying-in-germany"},
    {"pais": "IT", "sistema": "Sistema de créditos CFU/CFU", "unidade": "CFU (1 crédito = 25 horas)", "ano_integral": "60 CFU", "graduacao": "180 CFU (laurea, 3 anos)", "mestrado": "120 CFU (laurea magistrale, 2 anos)", "parcial": "30 CFU por ano", "carga_horaria_aula": "20 a 24 horas semanais de aula mais laboratório", "fonte": "Università di Bologna", "url": "https://www.unibo.it/en"},
    {"pais": "NL", "sistema": "Sistema de créditos ECTS", "unidade": "Crédito ECTS (25 a 30 horas)", "ano_integral": "60 ECTS", "graduacao": "180 ECTS (bachelor, 3 anos)", "mestrado": "60 a 120 ECTS (master, 1 a 2 anos)", "parcial": "30 ECTS por ano (parttime)", "carga_horaria_aula": "16 a 20 horas semanais de aula mais projetos em grupo", "fonte": "Study in NL", "url": "https://www.studyinnl.nl/"},
    {"pais": "BE", "sistema": "Sistema de créditos ECTS", "unidade": "Crédito ECTS (25 a 30 horas)", "ano_integral": "60 ECTS", "graduacao": "180 ECTS (bachelier, 3 anos)", "mestrado": "120 ECTS (master, 2 anos) ou 60 ECTS após schakelprogramma", "parcial": "30 ECTS por ano", "carga_horaria_aula": "18 a 22 horas semanais de aula", "fonte": "Study in Flanders", "url": "https://www.studyinflanders.be/"},
    {"pais": "AT", "sistema": "Sistema de créditos ECTS", "unidade": "Crédito ECTS (25 a 30 horas)", "ano_integral": "60 ECTS", "graduacao": "180 ECTS (Bachelor, 3 anos)", "mestrado": "120 ECTS (Master, 2 anos)", "parcial": "30 ECTS por ano", "carga_horaria_aula": "18 a 20 horas semanais de aula", "fonte": "OeAD", "url": "https://www.oead.at/en/"},
    {"pais": "IE", "sistema": "Créditos nacionais (ECTS na transferência)", "unidade": "Crédito equivalente a 10 horas de aprendizagem", "ano_integral": "60 ECTS", "graduacao": "180 ECTS (honours degree, 4 anos)", "mestrado": "90 a 120 ECTS (1 a 2 anos)", "parcial": "30 ECTS por ano", "carga_horaria_aula": "20 a 24 horas semanais de aula e laboratório", "fonte": "Education in Ireland", "url": "https://www.educationinireland.com/en/"},
    {"pais": "SE", "sistema": "Sistema de créditos sueco (hp)", "unidade": "1 crédito (hp) = cerca de 1 hora de aula por semana no semestre", "ano_integral": "60 hp por ano acadêmico", "graduacao": "180 hp (kandidat, 3 anos)", "mestrado": "120 hp (master, 2 anos)", "parcial": "30 hp por ano", "carga_horaria_aula": "20 a 25 horas semanais no total de aula e estudo", "fonte": "Migrationsverket", "url": "https://www.migrationsverket.se/en/you-want-to-apply/study/higher-education.html"},
    {"pais": "DK", "sistema": "Sistema de créditos ECTS", "unidade": "Crédito ECTS (25 a 30 horas)", "ano_integral": "60 ECTS", "graduacao": "180 ECTS (bachelor, 3 anos)", "mestrado": "120 ECTS (kandidat, 2 anos)", "parcial": "30 ECTS por ano", "carga_horaria_aula": "20 a 24 horas semanais de aula e projeto", "fonte": "Study in Denmark", "url": "https://studyindenmark.dk/"},
    {"pais": "FI", "sistema": "Sistema de créditos ECTS", "unidade": "Crédito ECTS (25 a 30 horas)", "ano_integral": "60 ECTS", "graduacao": "180 ECTS (kandidaatti, 3 anos)", "mestrado": "120 ECTS (maisteri, 2 anos)", "parcial": "30 ECTS por ano", "carga_horaria_aula": "20 a 25 horas semanais de aula e estudo guiado", "fonte": "Study in Finland", "url": "https://www.studyinfinland.fi/"},
    {"pais": "NO", "sistema": "Sistema de créditos ECTS", "unidade": "Crédito ECTS (25 a 30 horas)", "ano_integral": "60 ECTS", "graduacao": "180 ECTS (bachelor, 3 anos)", "mestrado": "120 ECTS (master, 2 anos)", "parcial": "30 ECTS por ano", "carga_horaria_aula": "20 horas semanais de aula mais trabalho autônomo", "fonte": "Diretório de Educação Superior da Noruega", "url": "https://www.uhr.no/en/"},
    {"pais": "PL", "sistema": "Sistema de créditos ECTS", "unidade": "Crédito ECTS (25 a 30 horas)", "ano_integral": "60 ECTS", "graduacao": "180 ECTS (licencjat, 3 anos)", "mestrado": "90 a 120 ECTS (magister, 2 anos)", "parcial": "30 ECTS por ano", "carga_horaria_aula": "20 a 26 horas semanais de aula", "fonte": "Ministério da Educação da Polônia", "url": "https://www.gov.pl/en/"},
    {"pais": "CZ", "sistema": "Sistema de créditos ECTS", "unidade": "Crédito ECTS (25 a 30 horas)", "ano_integral": "60 ECTS", "graduacao": "180 ECTS (bakalář, 3 anos)", "mestrado": "120 ECTS (magistr, 2 anos)", "parcial": "30 ECTS por ano", "carga_horaria_aula": "20 a 25 horas semanais de aula e laboratório", "fonte": "Ministério da Educação da República Tcheca", "url": "https://www.msmt.cz/"},
    {"pais": "HU", "sistema": "Sistema de créditos ECTS", "unidade": "Crédito ECTS (25 a 30 horas)", "ano_integral": "60 ECTS", "graduacao": "180 ECTS (alapfokozat, 3 anos)", "mestrado": "120 ECTS (mesterfokozat, 2 anos)", "parcial": "30 ECTS por ano", "carga_horaria_aula": "20 a 24 horas semanais de aula", "fonte": "Tempus Public Foundation", "url": "https://www.stipendiumhungaricum.hu/"},
    {"pais": "GR", "sistema": "Sistema de créditos ECTS", "unidade": "Crédito ECTS (25 a 30 horas)", "ano_integral": "60 ECTS", "graduacao": "180 ECTS (ptychio, 4 anos)", "mestrado": "90 a 120 ECTS (2 anos)", "parcial": "30 ECTS por ano", "carga_horaria_aula": "20 a 25 horas semanais de aula", "fonte": "Ministério de Migração e Asilo da Grécia", "url": "https://www.migration.gov.gr/"},
    {"pais": "RO", "sistema": "Sistema de créditos ECTS", "unidade": "Crédito ECTS (25 a 30 horas)", "ano_integral": "60 ECTS", "graduacao": "180 ECTS (licență, 3 anos)", "mestrado": "120 ECTS (master, 2 anos)", "parcial": "30 ECTS por ano", "carga_horaria_aula": "20 a 26 horas semanais de aula", "fonte": "Ministério da Educação da Romênia", "url": "https://www.mec.gov.ro/"},
    {"pais": "BG", "sistema": "Sistema de créditos ECTS", "unidade": "Crédito ECTS (25 a 30 horas)", "ano_integral": "60 ECTS", "graduacao": "180 ECTS (бакалавър, 3 anos)", "mestrado": "120 ECTS (магистър, 2 anos)", "parcial": "30 ECTS por ano", "carga_horaria_aula": "20 a 26 horas semanais de aula", "fonte": "Ministério da Educação da Bulgária", "url": "https://www.mgov.bg/"},
    {"pais": "UK", "sistema": "Créditos CATS (120 créditos por ano acadêmico)", "unidade": "CATS: 10 a 12 horas de aprendizagem por crédito", "ano_integral": "120 créditos por ano (360 créditos na graduação)", "graduacao": "360 créditos (graduação, 3 anos em geral)", "mestrado": "180 créditos (MSc, 1 ano)", "parcial": "60 créditos por ano (part-time)", "carga_horaria_aula": "20 a 25 horas semanais de aula, seminário e projeto", "fonte": "GOV.UK", "url": "https://www.gov.uk/student-visa"},
]

TRABALHO_ESTUDANTE = [
    {"pais": "DE", "limite_horas": "Até 140 dias cheios ou 280 dias de meio período por ano, ou até 20 horas por semana", "ferias": "Trabalho em tempo integral permitido nas férias, sem limite de dias", "autorizacao": "Sem autorização adicional dentro do limite; acima disso, é necessária autorização da agência de emprego", "progresso_minimo": "Renovação do visto exige progresso adequado nos estudos", "fonte": "Make it in Germany (BMWE)", "url": "https://www.make-it-in-germany.com/en/visa-recognition/visa-types/studying", "coleta": "online", "origem": "online"},
    {"pais": "SE", "limite_horas": "Até 15 horas por semana no período letivo (regra em vigor desde 11 de junho de 2026)", "ferias": "Trabalho ilimitado em junho, julho e agosto", "autorizacao": "Sem autorização adicional; trabalho ligado à educação, representação estudantil, administração, estágio ou pesquisa na universidade é isento do limite", "progresso_minimo": "37,5 créditos no primeiro ano e 45 créditos por ano a partir do segundo ano", "fonte": "Migrationsverket", "url": "https://www.migrationsverket.se/en/news/2026-05-25-new-rules-for-residence-permits-for-studies-in-higher-education.html", "coleta": "online", "origem": "online"},
    {"pais": "UK", "limite_horas": "Até 20 horas por semana no período letivo para cursos de nível superior", "ferias": "Tempo integral nas férias acadêmicas", "autorizacao": "Inscrito no Student visa do patrocinador; proibido trabalho autônomo e determinadas funções", "progresso_minimo": "O patrocinador informa a imigração em caso de abandono do curso", "fonte": "GOV.UK", "url": "https://www.gov.uk/student-visa", "coleta": "online", "origem": "online"},
    {"pais": "NL", "limite_horas": "Até 16 horas por semana no período acadêmico, ou tempo integral em junho, julho e agosto", "ferias": "Tempo integral em junho, julho e agosto", "autorizacao": "Permissão de trabalho (TWV) solicitada pela instituição de ensino; estudantes de UE são isentos", "progresso_minimo": "Renovação exige progresso nos estudos conforme o diploma", "fonte": "IND", "url": "https://www.ind.nl/en/residence-permits/study", "coleta": "referência", "origem": "referência"},
    {"pais": "IE", "limite_horas": "Até 20 horas por semana no período letivo", "ferias": "40 horas por semana em junho, julho e agosto e em períodos de férias reconhecidos", "autorizacao": "Permissão de estudo com autorização de trabalho automática para programas de nível superior", "progresso_minimo": "Renovação exige progresso acadêmico comprovado", "fonte": "Irish Immigration Service", "url": "https://www.irishimmigration.ie/", "coleta": "referência", "origem": "referência"},
    {"pais": "FR", "limite_horas": "Até 964 horas por ano (60% da carga legal de um tempo integral)", "ferias": "Incluído no limite anual de horas", "autorizacao": "Sem autorização adicional; declarado na folha de pagamento como atividade secundária", "progresso_minimo": "Renovação do VLS-TS exige comprovação de progresso nos estudos", "fonte": "Service-public.fr", "url": "https://www.service-public.fr/", "coleta": "referência", "origem": "referência"},
    {"pais": "ES", "limite_horas": "Até 30 horas por semana quando compatível com o horário de estudos", "ferias": "Compatibilidade de trabalho com os estudos reconhecida pela Oficina de Estrangeiros", "autorizacao": "Autorização de compatibilidade com estudos, com validade de até 3 anos e renovação automática se não houver oposição", "progresso_minimo": "Renovação da autorização de residência exige matrícula ativa e progresso", "fonte": "Ministério para a Inclusão, Segurança Social e Migrações", "url": "https://www.inclusion.gob.es/", "coleta": "referência", "origem": "referência"},
    {"pais": "PT", "limite_horas": "Trabalho compatível com os estudos, sem limite fixado em lei para o período letivo", "ferias": "Permitido em tempo integral nas férias", "autorizacao": "Comunicação prévia à AIMA para manutenção do título de residência; vínculo de trabalho comum", "progresso_minimo": "Renovação do título exige matrícula ativa e meios suficientes", "fonte": "AIMA", "url": "https://www.aima.gov.pt/", "coleta": "referência", "origem": "referência"},
    {"pais": "BE", "limite_horas": "Até 20 horas por semana no período letivo, com contrato de trabalho de estudante", "ferias": "Tempo integral nas férias escolares", "autorizacao": "Empregador solicita a autorização de trabalho; estudantes de UE são isentos", "progresso_minimo": "Renovação do visto exige matrícula ativa", "fonte": "Belgium.be", "url": "https://www.belgium.be/", "coleta": "referência", "origem": "referência"},
    {"pais": "AT", "limite_horas": "Até 20 horas por semana no período letivo", "ferias": "Tempo integral nas férias, mediante autorização", "autorizacao": "Autorização de trabalho do AMS (agência de emprego) durante o período letivo", "progresso_minimo": "Renovação do visto exige progresso nos estudos", "fonte": "AMS Áustria", "url": "https://www.ams.at/", "coleta": "referência", "origem": "referência"},
    {"pais": "IT", "limite_horas": "Até 20 horas por semana e 1.040 horas por ano", "ferias": "Incluído no limite anual", "autorizacao": "Trabalho subordinado compatível com os estudos, com anotação no permesso di soggiorno", "progresso_minimo": "Renovação do permesso exige matrícula ativa e progresso", "fonte": "Ministério do Trabalho da Itália", "url": "https://www.lavoro.gov.it/", "coleta": "referência", "origem": "referência"},
    {"pais": "FI", "limite_horas": "Até 30 horas por semana no período letivo", "ferias": "Sem limite nas férias", "autorizacao": "Sem autorização adicional se a renda for compatível com os estudos", "progresso_minimo": "Renovação exige progresso nos estudos", "fonte": "Migri (Finlândia)", "url": "https://migri.fi/", "coleta": "referência", "origem": "referência"},
    {"pais": "DK", "limite_horas": "Trabalho permitido nas condições do residence permit de estudante; regra por programa e nacionalidade", "ferias": "Períodos de férias com trabalho em tempo integral", "autorizacao": "Incluído no permit emitido para estudo", "progresso_minimo": "Renovação exige progresso acadêmico", "fonte": "Study in Denmark", "url": "https://studyindenmark.dk/", "coleta": "referência", "origem": "referência"},
    {"pais": "NO", "limite_horas": "Até 20 horas por semana no período letivo", "ferias": "Tempo integral nas férias", "autorizacao": "Study permit com autorização de trabalho automática dentro do limite", "progresso_minimo": "Renovação exige progresso nos estudos", "fonte": "Diretório de Educação Superior da Noruega", "url": "https://www.uhr.no/en/", "coleta": "referência", "origem": "referência"},
    {"pais": "PL", "limite_horas": "Sem limite legal de horas para estudantes com visto de estudo", "ferias": "Trabalho em tempo integral permitido", "autorizacao": "Dispensa de autorização de trabalho enquanto vigente o visto de estudo", "progresso_minimo": "Renovação do visto exige matrícula ativa", "fonte": "Governo da Polônia", "url": "https://www.gov.pl/en/", "coleta": "referência", "origem": "referência"},
    {"pais": "CZ", "limite_horas": "Sem limite legal de horas para estudantes com visto de longa duração para estudo", "ferias": "Trabalho em tempo integral permitido", "autorizacao": "Dispensa de autorização de trabalho para estudantes com visto de estudo", "progresso_minimo": "Renovação do visto exige matrícula ativa", "fonte": "Ministério do Interior da República Tcheca", "url": "https://www.mvcr.cz/", "coleta": "referência", "origem": "referência"},
    {"pais": "HU", "limite_horas": "Sem limite legal de horas para estudantes com residence permit de estudo", "ferias": "Trabalho em tempo integral permitido", "autorizacao": "Dispensa de autorização de trabalho para residentes por estudo", "progresso_minimo": "Renovação exige matrícula ativa", "fonte": "Tempus Public Foundation", "url": "https://www.stipendiumhungaricum.hu/", "coleta": "referência", "origem": "referência"},
    {"pais": "GR", "limite_horas": "Trabalho compatível com os estudos mediante autorização de trabalho", "ferias": "Tempo integral nas férias", "autorizacao": "Autorização de trabalho compatível com o visto de estudo", "progresso_minimo": "Renovação do visto exige matrícula ativa", "fonte": "Ministério de Migração e Asilo da Grécia", "url": "https://www.migration.gov.gr/", "coleta": "referência", "origem": "referência"},
    {"pais": "RO", "limite_horas": "Sem limite legal de horas para estudantes com visto de longa duração para estudo", "ferias": "Trabalho em tempo integral permitido", "autorizacao": "Dispensa de autorização de trabalho para residentes por estudo", "progresso_minimo": "Renovação do visto exige matrícula ativa", "fonte": "Ministério da Educação da Romênia", "url": "https://www.mec.gov.ro/", "coleta": "referência", "origem": "referência"},
    {"pais": "BG", "limite_horas": "Sem limite legal de horas para estudantes com visto de longa duração para estudo", "ferias": "Trabalho em tempo integral permitido", "autorizacao": "Dispensa de autorização de trabalho para residentes por estudo", "progresso_minimo": "Renovação do visto exige matrícula ativa", "fonte": "Ministério da Educação da Bulgária", "url": "https://www.mgov.bg/", "coleta": "referência", "origem": "referência"},
    {"pais": "CH", "limite_horas": "Até 15 horas por semana no período letivo e tempo integral nas férias", "ferias": "Tempo integral nas férias", "autorizacao": "Autorização de trabalho vinculada à autorização de residência de estudante", "progresso_minimo": "Renovação exige progresso nos estudos", "fonte": "Estado do Cântono de Zurique", "url": "https://www.zh.ch/en/", "coleta": "referência", "origem": "referência"},
]

TIPOS_VAGA = [
    {"tipo": "Assistente de pesquisa (HiWi / student assistant)", "onde": "Grupos de pesquisa universitários, laboratórios de ciência da computação e de biotecnologia", "remuneracao": "€ 12 a € 18 por hora na Alemanha; € 13 a € 20 por hora em outros países com piso alto", "requisitos": "Vínculo estudantil ativo, conhecimento da área e, em muitos casos, professor responsável como referência", "horas": "10 a 20 horas por semana, compatível com o limite do visto"},
    {"tipo": "Monitor ou tutor (tutorium / moniteur)", "onde": "Disciplinas de graduação: programação, matemática, química e laboratório", "remuneracao": "€ 12 a € 20 por hora, ou bolsa interna da universidade", "requisitos": "Ter aprovado a disciplina com boa nota e proficiência no idioma de ensino", "horas": "5 a 10 horas por semana"},
    {"tipo": "Estágio remunerado (prácticas / stage)", "onde": "Empresas de tecnologia, indústria de alimentos, laboratórios e institutos de pesquisa", "remuneracao": "€ 600 a € 1.500 por mês, conforme país e setor", "requisitos": "Matrícula ativa, convênio de estágio da universidade e seguro-saúde", "horas": "20 a 40 horas por semana conforme o acordo"},
    {"tipo": "Trabalho em campus", "onde": "Bibliotecas, cantinas, laboratórios de informática e serviços de estudantes", "remuneracao": "€ 11 a € 16 por hora", "requisitos": "Matrícula ativa e disponibilidade de horário; em geral sem exigência de idioma local", "horas": "8 a 16 horas por semana"},
    {"tipo": "Trabalho em hospitalidade e varejo", "onde": "Restaurantes, hotéis, supermercados e eventos", "remuneracao": "Piso legal por hora ou salário mínimo mensal proporcional", "requisitos": "Idioma local em nível de conversação e disponibilidade em fim de semana", "horas": "10 a 20 horas por semana, mais turnos nas férias"},
    {"tipo": "Trabalho remoto para empresa do próprio país", "onde": "Plataformas de trabalho remoto e empresas brasileiras com operação na Europa", "remuneracao": "€ 800 a € 2.500 por mês conforme função", "requisitos": "Conectividade, fuso compatível e, para não-UE, verificação da compatibilidade com o visto de estudante", "horas": "10 a 20 horas por semana"},
    {"tipo": "Atividade assistencial na própria universidade", "onde": "Representação estudantil, administração, estágio pedagógico e pesquisa artística", "remuneracao": "Função remunerada conforme tabela da instituição", "requisitos": "Vínculo com o programa de estudos; isento do limite de horas em países como a Suécia", "horas": "Conforme o vínculo e o limite legal do país"},
    {"tipo": "Trabalho em pesquisa aplicada com empresa (projeto com bolsa)", "onde": "Parcerias universidade-empresa e doutorados industriais", "remuneracao": "Bolsa de projeto ou contrato da empresa, € 1.200 a € 2.500 por mês", "requisitos": "Seleção pelo grupo de pesquisa e plano de projeto com empresa parceira", "horas": "Integral ou parcial conforme o contrato"},
]

JORNADA_LEGAL = {
    "PT": 40, "ES": 37.5, "FR": 35, "DE": 40, "IT": 40, "NL": 40, "BE": 40, "AT": 40,
    "IE": 40, "FI": 37.5, "DK": 37, "SE": 40, "NO": 40, "PL": 40, "CZ": 40, "HU": 40,
    "GR": 40, "RO": 40, "BG": 40, "EE": 40, "LV": 40, "LT": 40, "HR": 40, "SK": 40,
    "SI": 40, "LU": 40,
}

FAIXA_HORA_ESTUDANTE = {
    "PT": "€ 6,00 a € 11,00", "ES": "€ 8,00 a € 14,00", "FR": "€ 12,00 a € 17,00",
    "DE": "€ 12,50 a € 18,00", "IT": "€ 8,00 a € 14,00", "NL": "€ 12,00 a € 18,00",
    "BE": "€ 11,00 a € 17,00", "AT": "€ 11,00 a € 16,00", "IE": "€ 12,00 a € 18,00",
    "FI": "€ 12,00 a € 17,00", "DK": "€ 15,00 a € 22,00", "SE": "€ 13,00 a € 19,00",
    "NO": "€ 16,00 a € 24,00", "PL": "€ 5,00 a € 9,00", "CZ": "€ 6,00 a € 11,00",
    "HU": "€ 5,00 a € 9,00", "GR": "€ 6,00 a € 10,00", "RO": "€ 5,00 a € 9,00",
    "BG": "€ 4,00 a € 8,00", "EE": "€ 8,00 a € 13,00", "LV": "€ 6,00 a € 10,00",
    "LT": "€ 6,00 a € 11,00", "HR": "€ 6,00 a € 10,00", "SK": "€ 6,00 a € 11,00",
    "SI": "€ 8,00 a € 13,00", "LU": "€ 14,00 a € 20,00",
}

PORTAIS = [
    ("Make it in Germany: visto de estudo e trabalho", "https://www.make-it-in-germany.com/en/visa-recognition/visa-types/studying"),
    ("Migrationsverket: novas regras de estudo em 2026", "https://www.migrationsverket.se/en/news/2026-05-25-new-rules-for-residence-permits-for-studies-in-higher-education.html"),
    ("GOV.UK: Student visa", "https://www.gov.uk/student-visa"),
    ("IND Países Baixos: residência para estudo", "https://www.ind.nl/en/residence-permits/study"),
    ("Irish Immigration Service", "https://www.irishimmigration.ie/"),
    ("Service-public.fr", "https://www.service-public.fr/"),
    ("Ministério para a Inclusão e Migrações (Espanha)", "https://www.inclusion.gob.es/"),
    ("AIMA Portugal", "https://www.aima.gov.pt/"),
    ("AMS Áustria", "https://www.ams.at/"),
    ("Migri Finlândia", "https://migri.fi/"),
    ("Belgium.be", "https://www.belgium.be/"),
    ("DGES Portugal", "https://www.dges.gov.pt/"),
]


def _salarios_minimos() -> dict:
    dados = carregar_json("eurostat_salarios_minimos.json")
    mapa = {}
    for registro in dados:
        if isinstance(registro, dict) and registro.get("pais"):
            mapa[registro["pais"]] = registro
    return mapa


def _construir_salarios() -> list:
    minimos = _salarios_minimos()
    linhas = []
    for pais in sorted(set(list(JORNADA_LEGAL) + list(minimos))):
        jornada = JORNADA_LEGAL.get(pais, 40)
        registro = minimos.get(pais)
        salario_mes = registro.get("salario_minimo_eur_mes") if registro else None
        horas_mes = round(jornada * 52 / 12, 1)
        hora = round(salario_mes / horas_mes, 2) if salario_mes else None
        linhas.append(
            {
                "pais": pais,
                "salario_minimo_mes_eur": salario_mes,
                "periodo": registro.get("periodo", "") if registro else "",
                "jornada_semanal_legal_horas": jornada,
                "horas_mes_equivalentes": horas_mes,
                "salario_minimo_hora_eur": hora,
                "faixa_hora_trabalho_estudante": FAIXA_HORA_ESTUDANTE.get(pais, "não informado"),
                "renda_estimada_15h_semana_eur": round(hora * 15 * 4.33, 2) if hora else None,
                "fonte": "Eurostat (earn_mw_cur) e jornada legal nacional" if registro else "Jornada legal nacional, sem salário mínimo nacional",
                "url": "https://ec.europa.eu/eurostat" if registro else "",
                "coleta": "online" if registro else "referência",
                "origem": "online" if registro else "referência",
            }
        )
    return linhas


def coletar_carga_horaria() -> dict:
    portais = []
    for nome, url in PORTAIS:
        try:
            r = requests.get(url, headers=HEADERS, timeout=TIMEOUT, allow_redirects=True)
            portais.append(
                {
                    "portal": nome,
                    "url": url,
                    "status_http": r.status_code,
                    "acessivel": r.status_code == 200,
                    "coleta": "online",
                    "origem": "online",
                    "fonte": nome,
                }
            )
        except Exception as e:
            portais.append(
                {
                    "portal": nome,
                    "url": url,
                    "status_http": str(e)[:60],
                    "acessivel": False,
                    "coleta": "online",
                    "origem": "online",
                    "fonte": nome,
                }
            )

    salarios = _construir_salarios()
    dados = {
        "ano_referencia": 2026,
        "regra_ects": (
            "No sistema ECTS, 1 crédito equivale a 25 a 30 horas de trabalho total do estudante "
            "(aula, estudo autônomo, laboratório e avaliação). O tempo integral equivale a 60 créditos por ano, "
            "o que corresponde a 1.500 a 1.800 horas de trabalho acadêmico por ano; o tempo parcial equivale a 30 créditos."
        ),
        "sistema_creditos": SISTEMA_CREDITOS,
        "trabalho_estudante": TRABALHO_ESTUDANTE,
        "tipos_vaga": TIPOS_VAGA,
        "salarios_estudante": salarios,
        "portais_testados": portais,
    }
    caminho = salvar_json("carga_horaria.json", dados)
    total = len(SISTEMA_CREDITOS) + len(TRABALHO_ESTUDANTE) + len(TIPOS_VAGA) + len(salarios) + len(portais)
    imprimir_resumo("carga_horaria_bot", total, caminho, "online + base de referência")
    return dados


if __name__ == "__main__":
    coletar_carga_horaria()
