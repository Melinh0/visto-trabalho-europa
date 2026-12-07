from utils import salvar_json, imprimir_resumo

UNIVERSIDADES = [
    {"pais": "DE", "universidade": "TU Munich (TUM)", "programa": "M.Sc. Informatics / Bioinformatics", "mensalidade_anual_eur": "0 (universidade pública; taxa semestre ~€150)", "idioma": "Inglês", "fonte": "tum.de", "ano": 2026},
    {"pais": "DE", "universidade": "RWTH Aachen", "programa": "M.Sc. Data Science", "mensalidade_anual_eur": "0 (pública; taxa semestre ~€320)", "idioma": "Inglês", "fonte": "rwth-aachen.de", "ano": 2026},
    {"pais": "DE", "universidade": "University of Bonn", "programa": "M.Sc. Life Science Informatics", "mensalidade_anual_eur": "0 (pública; taxa semestre ~€330)", "idioma": "Inglês", "fonte": "uni-bonn.de", "ano": 2026},
    {"pais": "NL", "universidade": "TU Delft", "programa": "M.Sc. Computer Science / Bioinformatics", "mensalidade_anual_eur": "~€22.000/ano (não-UE)", "idioma": "Inglês", "fonte": "tudelft.nl", "ano": 2026},
    {"pais": "NL", "universidade": "University of Amsterdam", "programa": "M.Sc. Bioinformatics", "mensalidade_anual_eur": "~€20.000/ano (não-UE)", "idioma": "Inglês", "fonte": "uva.nl", "ano": 2026},
    {"pais": "PT", "universidade": "Universidade de Lisboa (IST)", "programa": "Mestrado em Engenharia Informática / Bioengenharia", "mensalidade_anual_eur": "~€3.000 a €7.000/ano (internacional)", "idioma": "Português/Inglês", "fonte": "tecnico.ulisboa.pt", "ano": 2026},
    {"pais": "PT", "universidade": "Universidade do Porto (FCUP/FEUP)", "programa": "Mestrado em Ciência de Dados / Bioinformática", "mensalidade_anual_eur": "~€3.000 a €4.500/ano (internacional)", "idioma": "Português/Inglês", "fonte": "up.pt", "ano": 2026},
    {"pais": "SE", "universidade": "KTH Royal Institute of Technology", "programa": "M.Sc. Machine Learning / Biotechnology", "mensalidade_anual_eur": "~SEK 190.000/ano (~€16.500, não-UE)", "idioma": "Inglês", "fonte": "kth.se", "ano": 2026},
    {"pais": "SE", "universidade": "Uppsala University", "programa": "M.Sc. Bioinformatics", "mensalidade_anual_eur": "~SEK 270.000/ano (~€23.500, não-UE)", "idioma": "Inglês", "fonte": "uu.se", "ano": 2026},
    {"pais": "IE", "universidade": "Trinity College Dublin / UCD", "programa": "M.Sc. Computer Science / Bioinformatics", "mensalidade_anual_eur": "~€20.000 a €28.000/ano (não-UE)", "idioma": "Inglês", "fonte": "tcd.ie / ucd.ie", "ano": 2026},
    {"pais": "FR", "universidade": "Université Paris-Saclay", "programa": "Master Informatique / Bioinformatique", "mensalidade_anual_eur": "~€243 (taxa nacional) + CVEC ~€100; alguns mestrados €3.000+", "idioma": "Inglês/Francês", "fonte": "universite-paris-saclay.fr", "ano": 2026},
    {"pais": "ES", "universidade": "Universitat de Barcelona (UB)", "programa": "Máster en Bioinformática / Ingeniería Informática", "mensalidade_anual_eur": "~€2.700 a €5.000/ano (pública catalã)", "idioma": "Espanhol/Inglês", "fonte": "ub.edu", "ano": 2026},
    {"pais": "BE", "universidade": "KU Leuven", "programa": "M.Sc. Bioinformatics / Computer Science", "mensalidade_anual_eur": "~€6.000/ano (não-UE)", "idioma": "Inglês", "fonte": "kul.be", "ano": 2026},
    {"pais": "AT", "universidade": "TU Wien", "programa": "M.Sc. Medical Informatics / Bioinformatics", "mensalidade_anual_eur": "~€1.500/ano (não-UE) + taxa semestre", "idioma": "Inglês/Alemão", "fonte": "tuwien.at", "ano": 2026},
    {"pais": "FI", "universidade": "Aalto University", "programa": "M.Sc. Computer Science / Life Science Technologies", "mensalidade_anual_eur": "~€12.000 a €15.000/ano (não-UE)", "idioma": "Inglês", "fonte": "aalto.fi", "ano": 2026},
]

BOLSAS = [
    {"pais": "UE (todos)", "bolsa": "Erasmus Mundus Joint Masters (EMJM)", "valor": "~€1.400/mês + seguro + ajuda de custo de instalação e viagem (até €4.000)", "duracao": "1 a 2 anos", "fonte": "erasmus-plus.ec.europa.eu", "ano": 2026},
    {"pais": "DE", "bolsa": "DAAD (mestrado/doutorado)", "valor": "Mestrado ~€934/mês; doutorado ~€1.200 a €1.300/mês + seguro + ajuda de custo", "duracao": "até 24 meses (mestrado) / 48 meses (doutorado)", "fonte": "daad.de", "ano": 2026},
    {"pais": "DE", "bolsa": "Deutschlandstipendium", "valor": "€300/mês (metade empresa, metade governo)", "duracao": "1 ano (renovável)", "fonte": "deutschlandstipendium.de", "ano": 2026},
    {"pais": "FR", "bolsa": "Bolsa Eiffel (Mestrado/Doutorado)", "valor": "~€1.181/mês (mestrado) / €1.700/mês (doutorado) + passagem aérea", "duracao": "12 a 36 meses", "fonte": "campusfrance.org", "ano": 2026},
    {"pais": "FR", "bolsa": "Bolsas Regionais / CROUS", "valor": "variável conforme região e critère social", "duracao": "anual", "fonte": "etudiant.gouv.fr", "ano": 2026},
    {"pais": "NL", "bolsa": "Orange Knowledge Programme (OKP) / Holland Scholarship", "valor": "Holland Scholarship: €5.000 (primeiro ano); OKP cobre mensalidade + €1.400/mês em programas elegíveis", "duracao": "conforme programa", "fonte": "studyinnl.nl / nuffic.nl", "ano": 2026},
    {"pais": "SE", "bolsa": "Swedish Institute Scholarships for Global Professionals (SISGP)", "valor": "cobre mensalidade integral + ~SEK 12.000/mês (~€1.040) + seguro + viagem", "duracao": "duração do programa (1-2 anos)", "fonte": "si.se", "ano": 2026},
    {"pais": "PT", "bolsa": "Bolsas FCT / Bolsas Internacionais do Governo de Portugal", "valor": "FCT doutorado: ~€2.100/mês (referência 2026); outras bolsas conforme edital", "duracao": "conforme edital", "fonte": "fct.pt", "ano": 2026},
    {"pais": "IE", "bolsa": "Government of Ireland International Scholarship", "valor": "cobre mensalidade integral + €10.000 de stipend (1 ano)", "duracao": "1 ano", "fonte": "hea.ie", "ano": 2026},
    {"pais": "ES", "bolsa": "Becas Fundación Carolina / MEC Espanha", "valor": "cobre mensalidade parcial ou integral + ajuda mensal (~€600 a €900)", "duracao": "conforme edital", "fonte": "fundacioncarolina.es", "ano": 2026},
    {"pais": "BE", "bolsa": "Bolsas ARES / VLIR-UOS (desenvolvimento)", "valor": "variável; programas de mestrado ~€5.000 a €12.000/ano de mensalidade coberta", "duracao": "conforme programa", "fonte": "ares-ac.be", "ano": 2026},
    {"pais": "UE (todos)", "bolsa": "Bolsas de universidade (institutional)", "valor": "cada universidade publica editais próprios (waiver de mensalidade ou bolsas parciais)", "duracao": "conforme edital", "fonte": "site de cada universidade listada", "ano": 2026},
]

TRABALHO_PARALELO = [
    {"pais": "DE", "regra": "Estudante internacional pode trabalhar 120 dias por ano em período integral ou 240 meias jornadas; fora do período letivo, sem limite de horas", "salario_referencia": "salário mínimo 2026-S2 (ver Capítulo 3)", "fonte": "Migrationsverket equivalente alemão: make-it-in-germany.com", "ano": 2026},
    {"pais": "NL", "regra": "Estudante não-UE com visto de estudante pode trabalhar até 16h/semana (ou full-time em junho/julho/agosto) com work permit do empregador", "salario_referencia": "salário mínimo por idade (2026)", "fonte": "ind.nl", "ano": 2026},
    {"pais": "PT", "regra": "Estudante pode trabalhar sem autorização adicional (comunicação prévia à AIMA); não pode exceder 50% do tempo parcial durante o período letivo", "salario_referencia": "salário mínimo nacional 2026", "fonte": "aima.gov.pt / sef.pt", "ano": 2026},
    {"pais": "SE", "regra": "Estudante com residence permit pode trabalhar sem limite de horas durante o curso; trabalho durante recessos também permitido", "salario_referencia": "não há salário mínimo legal; média por setor no Capítulo 3", "fonte": "migrationsverket.se", "ano": 2026},
    {"pais": "IE", "regra": "Estudante full-time pode trabalhar até 20h/semana durante o período letivo e 40h/semana nas férias escolares", "salario_referencia": "salário mínimo nacional 2026", "fonte": "irishimmigration.ie", "ano": 2026},
    {"pais": "FR", "regra": "Estudante pode trabalhar até 964h/ano (~80h/mês) sem autorização extra", "salario_referencia": "SMIC horário 2026", "fonte": "service-public.fr / ofii.fr", "ano": 2026},
    {"pais": "ES", "regra": "Estudante pode trabalhar até 30h/semana com autorização de compatibilidade da Oficina de Extranjería", "salario_referencia": "SMI 2026", "fonte": "inclusion.gob.es", "ano": 2026},
    {"pais": "BE", "regra": "Estudante não-UE pode trabalhar até 20h/semana com permissão de trabalho (período letivo) e full-time nas férias escolares", "salario_referencia": "salário mínimo 2026", "fonte": "belgium.be / workpermit.be", "ano": 2026},
    {"pais": "AT", "regra": "Estudante pode trabalhar até 20h/semana com permissão do AMS (Arbeitsmarktservice) durante o período letivo", "salario_referencia": "salário mínimo ou CCT 2026", "fonte": "ams.at", "ano": 2026},
    {"pais": "FI", "regra": "Estudante pode trabalhar até 30h/semana durante o período letivo (sem limite nas férias)", "salario_referencia": "salário médio por setor; sem mínimo legal nacional", "fonte": "migri.fi", "ano": 2026},
]


def coletar_academico() -> dict:
    dados = {
        "universidades": UNIVERSIDADES,
        "bolsas": BOLSAS,
        "trabalho_paralelo_estudante": TRABALHO_PARALELO,
    }
    caminho = salvar_json("academico.json", dados)
    total = len(UNIVERSIDADES) + len(BOLSAS) + len(TRABALHO_PARALELO)
    imprimir_resumo("academico_bot", total, caminho, "base de referência")
    return dados


if __name__ == "__main__":
    coletar_academico()