import requests

from config import HEADERS, TIMEOUT
from utils import salvar_json, imprimir_resumo

PORTAIS = [
    ("Alemanha: Study in Germany (DAAD)", "https://www.study-in-germany.de/en/", "Prazos e universidades públicas alemãs"),
    ("Áustria: Study in Austria (OeAD)", "https://studyinaustria.at/", "Prazos de admissão na Áustria"),
    ("Noruega: Study in Norway", "https://studyinnorway.no/", "Prazos e Quota Scheme norueguês"),
    ("Espanha: Universidades públicas", "https://www.universidades.gob.es/", "Prazos de admissão e transferência"),
    ("França: Campus France", "https://www.campusfrance.org/en", "Calendário Parcoursup, MonMaster e Campus France"),
    ("Itália: Studiare in Italia", "https://www.studiare-in-italia.it/", "Pré-inscrições Universitaly e bolsas"),
    ("Reino Unido: UCAS", "https://www.ucas.com/", "Prazos de graduação e pós-graduação"),
    ("Irlanda: CAO", "https://www.cao.ie/", "Prazos de admissão na Irlanda"),
    ("Países Baixos: Study in NL", "https://www.studyinnl.nl/", "Prazos de mestrado para não-UE"),
    ("Suécia: University Admissions", "https://www.universityadmissions.se/", "Prazos para não-UE (outubro a janeiro)"),
    ("Finlândia: Study in Finland", "https://www.studyinfinland.fi/", "Candidatura conjunta de janeiro"),
    ("Dinamarca: Optagelse", "https://www.optagelse.dk/", "Prazos de admissão dinamarqueses"),
    ("Polônia: IRK / NAWA", "https://irk.msz.gov.pl/", "Prazos de admissão na Polônia"),
    ("Hungria: Stipendium Hungaricum", "https://stipendiumhungaricum.hu/", "Prazo de novembro a janeiro"),
    ("Portugal: DGES", "https://www.dges.gov.pt/", "Concursos nacionais e estudantes internacionais"),
]

UNIVERSIDADES_PUBLICAS = [
    {"pais": "DE", "cidade": "Munique", "universidade": "TU Munich (TUM)", "propina": "sem propina (pública); taxa semestral aprox. €150", "aceita_estrangeiros": "Sim", "visto": "Visto de estudante (Studierendenvisum)", "fonte": "tum.de", "url": "https://www.tum.de/en/"},
    {"pais": "DE", "cidade": "Aachen (interior)", "universidade": "RWTH Aachen", "propina": "sem propina (pública); taxa semestral aprox. €320", "aceita_estrangeiros": "Sim", "visto": "Visto de estudante", "fonte": "rwth-aachen.de", "url": "https://www.rwth-aachen.de/en/"},
    {"pais": "DE", "cidade": "Bona (interior)", "universidade": "Universität Bonn", "propina": "sem propina (pública); taxa semestral aprox. €330", "aceita_estrangeiros": "Sim", "visto": "Visto de estudante", "fonte": "uni-bonn.de", "url": "https://www.uni-bonn.de/en"},
    {"pais": "DE", "cidade": "Heidelberg (interior)", "universidade": "Universität Heidelberg", "propina": "sem propina (pública); taxa semestral aprox. €170", "aceita_estrangeiros": "Sim", "visto": "Visto de estudante", "fonte": "uni-heidelberg.de", "url": "https://www.uni-heidelberg.de/en"},
    {"pais": "DE", "cidade": "Karlsruhe (interior)", "universidade": "KIT (Karlsruhe Institute of Technology)", "propina": "sem propina (pública); taxa semestral aprox. €190", "aceita_estrangeiros": "Sim", "visto": "Visto de estudante", "fonte": "kit.edu", "url": "https://www.kit.edu/english/"},
    {"pais": "DE", "cidade": "Dresden (interior)", "universidade": "TU Dresden", "propina": "sem propina (pública); taxa semestral aprox. €290", "aceita_estrangeiros": "Sim", "visto": "Visto de estudante", "fonte": "tu-dresden.de", "url": "https://tu-dresden.de/"},
    {"pais": "DE", "cidade": "Gießen (interior)", "universidade": "Justus Liebig University Giessen", "propina": "sem propina (pública); taxa semestral aprox. €300", "aceita_estrangeiros": "Sim", "visto": "Visto de estudante", "fonte": "uni-giessen.de", "url": "https://www.uni-giessen.de/"},
    {"pais": "DE", "cidade": "Geisenheim (interior)", "universidade": "Hochschule Geisenheim University", "propina": "sem propina; taxa semestral aprox. €300", "aceita_estrangeiros": "Sim", "visto": "Visto de estudante", "fonte": "hs-geisenheim.de", "url": "https://www.hs-geisenheim.de/"},
    {"pais": "DE", "cidade": "Estugarda (interior)", "universidade": "Universität Stuttgart", "propina": "sem propina (pública); taxa semestral aprox. €190", "aceita_estrangeiros": "Sim", "visto": "Visto de estudante", "fonte": "uni-stuttgart.de", "url": "https://www.uni-stuttgart.de/en/"},
    {"pais": "AT", "cidade": "Viena", "universidade": "TU Wien", "propina": "€1.500/ano para não-UE mais taxa semestral", "aceita_estrangeiros": "Sim", "visto": "Visto de estudante", "fonte": "tuwien.at", "url": "https://www.tuwien.at/en/"},
    {"pais": "AT", "cidade": "Viena", "universidade": "BOKU (Universidade de Recursos Naturais e Ciências da Vida)", "propina": "€1.500/ano para não-UE mais taxa semestral", "aceita_estrangeiros": "Sim", "visto": "Visto de estudante", "fonte": "boku.ac.at", "url": "https://boku.ac.at/en/"},
    {"pais": "AT", "cidade": "Graz (interior)", "universidade": "Universität Graz", "propina": "€1.500/ano para não-UE mais taxa semestral", "aceita_estrangeiros": "Sim", "visto": "Visto de estudante", "fonte": "uni-graz.at", "url": "https://www.uni-graz.at/en/"},
    {"pais": "AT", "cidade": "Innsbruck (interior)", "universidade": "Universität Innsbruck", "propina": "€1.500/ano para não-UE mais taxa semestral", "aceita_estrangeiros": "Sim", "visto": "Visto de estudante", "fonte": "uibk.ac.at", "url": "https://www.uibk.ac.at/en/"},
    {"pais": "AT", "cidade": "Tulln (interior)", "universidade": "BOKU (campus de Tulln)", "propina": "€1.500/ano para não-UE mais taxa semestral", "aceita_estrangeiros": "Sim", "visto": "Visto de estudante", "fonte": "boku.ac.at", "url": "https://boku.ac.at/en/"},
    {"pais": "NO", "cidade": "Trondheim (interior)", "universidade": "NTNU", "propina": "sem propina (pública); taxa semestral", "aceita_estrangeiros": "Sim", "visto": "Study permit", "fonte": "ntnu.edu", "url": "https://www.ntnu.edu/"},
    {"pais": "NO", "cidade": "Bergen (interior)", "universidade": "Universidade de Bergen (UiB)", "propina": "sem propina (pública); taxa semestral", "aceita_estrangeiros": "Sim", "visto": "Study permit", "fonte": "uib.no", "url": "https://www.uib.no/en"},
    {"pais": "NO", "cidade": "Ås (interior)", "universidade": "NMBU (Norwegian University of Life Sciences)", "propina": "sem propina (pública); taxa semestral", "aceita_estrangeiros": "Sim", "visto": "Study permit", "fonte": "nmbu.no", "url": "https://www.nmbu.no/en"},
    {"pais": "NO", "cidade": "Oslo", "universidade": "Universidade de Oslo (UiO)", "propina": "sem propina (pública); taxa semestral", "aceita_estrangeiros": "Sim", "visto": "Study permit", "fonte": "uio.no", "url": "https://www.uio.no/"},
    {"pais": "FR", "cidade": "Paris", "universidade": "Université Paris-Saclay", "propina": "€243/ano (taxa nacional) + CVEC €100", "aceita_estrangeiros": "Sim", "visto": "VLS-TS étudiant", "fonte": "universite-paris-saclay.fr", "url": "https://www.universite-paris-saclay.fr/"},
    {"pais": "FR", "cidade": "Grenoble (interior)", "universidade": "Université Grenoble Alpes", "propina": "€243/ano (taxa nacional) + CVEC €100", "aceita_estrangeiros": "Sim", "visto": "VLS-TS étudiant", "fonte": "univ-grenoble-alpes.fr", "url": "https://www.univ-grenoble-alpes.fr/en/"},
    {"pais": "FR", "cidade": "Rennes (interior)", "universidade": "Agrocampus Ouest", "propina": "€243/ano (taxa nacional) + CVEC €100", "aceita_estrangeiros": "Sim", "visto": "VLS-TS étudiant", "fonte": "agrocampus-ouest.fr", "url": "https://www.agrocampus-ouest.fr/"},
    {"pais": "FR", "cidade": "Montpellier (interior)", "universidade": "Université de Montpellier", "propina": "€243/ano (taxa nacional) + CVEC €100", "aceita_estrangeiros": "Sim", "visto": "VLS-TS étudiant", "fonte": "umontpellier.fr", "url": "https://www.umontpellier.fr/en/"},
    {"pais": "FR", "cidade": "Dijon (interior)", "universidade": "Université de Bourgogne", "propina": "€243/ano (taxa nacional) + CVEC €100", "aceita_estrangeiros": "Sim", "visto": "VLS-TS étudiant", "fonte": "u-bourgogne.fr", "url": "https://www.u-bourgogne.fr/"},
    {"pais": "CH", "cidade": "Zurique", "universidade": "ETH Zürich", "propina": "CHF 730/semestre (taxa universitária)", "aceita_estrangeiros": "Sim", "visto": "Autorização de residência de estudante", "fonte": "ethz.ch", "url": "https://ethz.ch/en.html"},
    {"pais": "CH", "cidade": "Lausanne", "universidade": "EPFL", "propina": "CHF 730/semestre (taxa universitária)", "aceita_estrangeiros": "Sim", "visto": "Autorização de residência de estudante", "fonte": "epfl.ch", "url": "https://www.epfl.ch/en/"},
    {"pais": "CH", "cidade": "Basileia", "universidade": "Universität Basel", "propina": "CHF 850/semestre (taxa universitária)", "aceita_estrangeiros": "Sim", "visto": "Autorização de residência de estudante", "fonte": "unibas.ch", "url": "https://www.unibas.ch/en/"},
    {"pais": "CH", "cidade": "Berna (interior)", "universidade": "Universidade de Berna", "propina": "CHF 850/semestre (taxa universitária)", "aceita_estrangeiros": "Sim", "visto": "Autorização de residência de estudante", "fonte": "unibe.ch", "url": "https://www.unibe.ch/"},
    {"pais": "IT", "cidade": "Bolonha (interior)", "universidade": "University of Bologna", "propina": "de €0 a €4.500/ano conforme renda (ISEE)", "aceita_estrangeiros": "Sim", "visto": "Visto de studio", "fonte": "unibo.it", "url": "https://www.unibo.it/"},
    {"pais": "IT", "cidade": "Placência (interior)", "universidade": "Università Cattolica del Sacro Cuore", "propina": "de €3.000 a €6.000/ano (privada com bolsas)", "aceita_estrangeiros": "Sim", "visto": "Visto de studio", "fonte": "unicatt.it", "url": "https://www.unicatt.it/"},
    {"pais": "ES", "cidade": "Barcelona", "universidade": "Universitat de Barcelona", "propina": "de €2.700 a €5.000/ano (pública catalã)", "aceita_estrangeiros": "Sim", "visto": "Visto de estudio", "fonte": "ub.edu", "url": "https://web.ub.edu/en/"},
    {"pais": "ES", "cidade": "Valência", "universidade": "Universitat Politècnica de València (UPV)", "propina": "de €2.200 a €4.000/ano (pública valenciana)", "aceita_estrangeiros": "Sim", "visto": "Visto de estudio", "fonte": "upv.es", "url": "https://www.upv.es/"},
    {"pais": "ES", "cidade": "Lleida (interior)", "universidade": "Universitat de Lleida", "propina": "de €2.700 a €5.000/ano (pública catalã)", "aceita_estrangeiros": "Sim", "visto": "Visto de estudio", "fonte": "udl.cat", "url": "https://www.udl.cat/en/"},
    {"pais": "ES", "cidade": "Sevilha (interior)", "universidade": "Universidad de Sevilla", "propina": "de €2.200 a €4.000/ano (pública andaluza)", "aceita_estrangeiros": "Sim", "visto": "Visto de estudio", "fonte": "us.es", "url": "https://www.us.es/"},
    {"pais": "PT", "cidade": "Lisboa", "universidade": "Universidade de Lisboa (IST)", "propina": "de €3.000 a €7.000/ano (internacional)", "aceita_estrangeiros": "Sim", "visto": "Visto de estudante (D2/D3)", "fonte": "tecnico.ulisboa.pt", "url": "https://tecnico.ulisboa.pt/en/education/"},
    {"pais": "PT", "cidade": "Coimbra (interior)", "universidade": "Universidade de Coimbra", "propina": "de €2.800 a €5.000/ano (internacional)", "aceita_estrangeiros": "Sim", "visto": "Visto de estudante", "fonte": "uc.pt", "url": "https://www.uc.pt/en"},
    {"pais": "PT", "cidade": "Braga (interior)", "universidade": "Universidade do Minho", "propina": "de €2.500 a €4.500/ano (internacional)", "aceita_estrangeiros": "Sim", "visto": "Visto de estudante", "fonte": "uminho.pt", "url": "https://www.uminho.pt/en"},
    {"pais": "PT", "cidade": "Aveiro (interior)", "universidade": "Universidade de Aveiro", "propina": "de €3.000 a €4.200/ano (internacional)", "aceita_estrangeiros": "Sim", "visto": "Visto de estudante", "fonte": "ua.pt", "url": "https://www.ua.pt/en"},
    {"pais": "PL", "cidade": "Varsóvia", "universidade": "University of Warsaw", "propina": "de €2.500 a €4.000/ano (propina para não-UE)", "aceita_estrangeiros": "Sim", "visto": "Visto nacional de estudo", "fonte": "uw.edu.pl", "url": "https://en.uw.edu.pl/"},
    {"pais": "PL", "cidade": "Varsóvia (interior)", "universidade": "Warsaw University of Life Sciences (SGGW)", "propina": "de €2.000 a €4.000/ano conforme programa", "aceita_estrangeiros": "Sim", "visto": "Visto nacional de estudo", "fonte": "sggw.edu.pl", "url": "https://www.sggw.edu.pl/"},
    {"pais": "PL", "cidade": "Breslávia (interior)", "universidade": "Wrocław University of Environmental and Life Sciences", "propina": "de €2.000 a €3.500/ano conforme programa", "aceita_estrangeiros": "Sim", "visto": "Visto nacional de estudo", "fonte": "upwr.edu.pl", "url": "https://upwr.edu.pl/en/"},
    {"pais": "CZ", "cidade": "Praga (interior)", "universidade": "Czech University of Life Sciences Prague (ČZU)", "propina": "de €3.000 a €6.000/ano (propina para não-UE)", "aceita_estrangeiros": "Sim", "visto": "Visto de longa duração para estudo", "fonte": "czu.cz", "url": "https://www.czu.cz/en"},
    {"pais": "HU", "cidade": "Gödöllő (interior)", "universidade": "Hungarian University of Agriculture and Life Sciences (MATE)", "propina": "de €3.000 a €6.000/ano (propina para não-UE)", "aceita_estrangeiros": "Sim", "visto": "Residence permit de estudante", "fonte": "uni-mate.hu", "url": "https://uni-mate.hu/"},
    {"pais": "SK", "cidade": "Nitra (interior)", "universidade": "Slovak University of Agriculture (SUA)", "propina": "de €3.000 a €5.500/ano (propina para não-UE)", "aceita_estrangeiros": "Sim", "visto": "Visto nacional de estudo", "fonte": "uniag.sk", "url": "https://www.uniag.sk/"},
    {"pais": "SI", "cidade": "Liubliana", "universidade": "University of Ljubljana (Biotechnical Faculty)", "propina": "de €3.000 a €5.000/ano (propina para não-UE)", "aceita_estrangeiros": "Sim", "visto": "Residence permit de estudante", "fonte": "bf.uni-lj.si", "url": "https://www.bf.uni-lj.si/"},
    {"pais": "RO", "cidade": "Bucareste", "universidade": "University of Agronomic Sciences and Veterinary Medicine (USAMV)", "propina": "de €2.000 a €4.000/ano conforme programa", "aceita_estrangeiros": "Sim", "visto": "Visto de longa duração para estudo", "fonte": "usamv.ro", "url": "https://www.usamv.ro/"},
    {"pais": "BG", "cidade": "Plovdiv (interior)", "universidade": "University of Food Technologies", "propina": "de €2.000 a €4.000/ano", "aceita_estrangeiros": "Sim", "visto": "Visto de longa duração para estudo", "fonte": "uft-plovdiv.bg", "url": "https://uft-plovdiv.bg/"},
    {"pais": "GR", "cidade": "Atenas", "universidade": "Agricultural University of Athens", "propina": "de €1.500 a €3.000/ano (pública)", "aceita_estrangeiros": "Sim", "visto": "Visto de estudo", "fonte": "aua.gr", "url": "https://www.aua.gr/"},
    {"pais": "HR", "cidade": "Zagreb (interior)", "universidade": "University of Zagreb (Faculdade de Tecnologia de Alimentos e Biotecnologia)", "propina": "de €2.500 a €4.500/ano conforme programa", "aceita_estrangeiros": "Sim", "visto": "Visto de estudante", "fonte": "pbf.unizg.hr", "url": "https://www.pbf.unizg.hr/"},
    {"pais": "EE", "cidade": "Tartu (interior)", "universidade": "Estonian University of Life Sciences", "propina": "de €6.000 a €11.000/ano (propina para não-UE)", "aceita_estrangeiros": "Sim", "visto": "Residence permit de estudante", "fonte": "emu.ee", "url": "https://emu.ee/en/"},
    {"pais": "LV", "cidade": "Jelgava (interior)", "universidade": "Latvia University of Life Sciences and Technologies", "propina": "de €4.000 a €8.000/ano (propina para não-UE)", "aceita_estrangeiros": "Sim", "visto": "Residence permit de estudante", "fonte": "llu.lv", "url": "https://www.llu.lv/en/"},
    {"pais": "LT", "cidade": "Kaunas (interior)", "universidade": "Kaunas University of Technology", "propina": "de €3.500 a €7.000/ano (propina para não-UE)", "aceita_estrangeiros": "Sim", "visto": "Residence permit de estudante", "fonte": "ktu.edu", "url": "https://en.ktu.edu/"},
    {"pais": "LU", "cidade": "Luxemburgo", "universidade": "University of Luxembourg", "propina": "isenção de propina em programas de pesquisa financiados", "aceita_estrangeiros": "Sim", "visto": "Autorização de estadia de estudante", "fonte": "uni.lu", "url": "https://www.uni.lu/en/"},
    {"pais": "SE", "cidade": "Estocolmo", "universidade": "KTH Royal Institute of Technology", "propina": "~SEK 155.000/ano (~€13.500) para não-UE", "aceita_estrangeiros": "Sim", "visto": "Residence permit de estudante", "fonte": "kth.se", "url": "https://www.kth.se/en"},
    {"pais": "SE", "cidade": "Alnarp (interior)", "universidade": "SLU (campus de Alnarp)", "propina": "~SEK 160.000/ano (~€14.000) para não-UE", "aceita_estrangeiros": "Sim", "visto": "Residence permit de estudante", "fonte": "slu.se", "url": "https://www.slu.se/en/"},
    {"pais": "FI", "cidade": "Helsínquia", "universidade": "University of Helsinki", "propina": "de €15.000 a €18.000/ano (propina para não-UE)", "aceita_estrangeiros": "Sim", "visto": "Residence permit de estudante", "fonte": "helsinki.fi", "url": "https://www.helsinki.fi/en"},
    {"pais": "DK", "cidade": "Aarhus (interior)", "universidade": "Aarhus University", "propina": "de €12.000 a €17.000/ano (propina para não-UE)", "aceita_estrangeiros": "Sim", "visto": "Residence permit de estudante", "fonte": "au.dk", "url": "https://www.au.dk/"},
    {"pais": "IE", "cidade": "Dublin", "universidade": "Trinity College Dublin", "propina": "de €20.000 a €28.000/ano (propina para não-UE)", "aceita_estrangeiros": "Sim", "visto": "Study visa", "fonte": "tcd.ie", "url": "https://www.tcd.ie/"},
    {"pais": "IE", "cidade": "Cork (interior)", "universidade": "University College Cork", "propina": "de €16.000 a €22.000/ano (propina para não-UE)", "aceita_estrangeiros": "Sim", "visto": "Study visa", "fonte": "ucc.ie", "url": "https://www.ucc.ie/en/"},
    {"pais": "UK", "cidade": "Manchester (interior)", "universidade": "University of Manchester", "propina": "de £12.000 a £28.000/ano (propina para não-UE)", "aceita_estrangeiros": "Sim", "visto": "Student visa", "fonte": "manchester.ac.uk", "url": "https://www.manchester.ac.uk/"},
    {"pais": "UK", "cidade": "Reading (interior)", "universidade": "University of Reading", "propina": "de £12.000 a £28.000/ano (propina para não-UE)", "aceita_estrangeiros": "Sim", "visto": "Student visa", "fonte": "reading.ac.uk", "url": "https://www.reading.ac.uk/"},
    {"pais": "NL", "cidade": "Eindhoven (interior)", "universidade": "TU Eindhoven", "propina": "de €18.000 a €22.000/ano (propina para não-UE)", "aceita_estrangeiros": "Sim", "visto": "MVV + residence permit", "fonte": "tue.nl", "url": "https://www.tue.nl/en/"},
    {"pais": "RU", "cidade": "Moscou", "universidade": "Skoltech", "propina": "coberta pela bolsa em programa com bolsa", "aceita_estrangeiros": "Sim (verificar restrições de visto vigentes)", "visto": "Visto de estudo (verificar restrições vigentes)", "fonte": "skoltech.ru", "url": "https://www.skoltech.ru/en/"},
]

CALENDARIO_EDITAIS = [
    {"pais": "PT", "rota": "Licenciatura (concurso nacional de acesso)", "quando_abre": "Candidaturas de janeiro a fevereiro; resultados de março a abril", "prazo_tipico": "Até meados de fevereiro (concurso nacional de acesso)", "inicio_aulas": "Setembro", "fonte": "dges.gov.pt", "url": "https://www.dges.gov.pt/"},
    {"pais": "PT", "rota": "Transferência e mudança de curso", "quando_abre": "Setembro a outubro (maioria das instituições) e janeiro a fevereiro em alguns casos", "prazo_tipico": "Até outubro, conforme calendário acadêmico da instituição", "inicio_aulas": "Fevereiro ou setembro", "fonte": "dges.gov.pt", "url": "https://www.dges.gov.pt/"},
    {"pais": "PT", "rota": "Mestrado (ingresso de graduados)", "quando_abre": "1ª fase de janeiro a março; 2ª fase de maio a junho; 3ª fase em setembro", "prazo_tipico": "Até março (1ª fase) e junho (2ª fase)", "inicio_aulas": "Setembro ou outubro", "fonte": "tecnico.ulisboa.pt", "url": "https://tecnico.ulisboa.pt/en/education/masters-programmes/"},
    {"pais": "PT", "rota": "Estudante internacional (licenciatura e mestrado)", "quando_abre": "Março a maio na maioria das universidades; algumas com 1ª fase em dezembro", "prazo_tipico": "Até maio, conforme edital de cada universidade", "inicio_aulas": "Setembro ou outubro", "fonte": "studyinportugal", "url": "https://www.studyinportugal.pt/"},
    {"pais": "PT", "rota": "Visto de estudante", "quando_abre": "Após a carta de aceite; consulado aceita pedidos até 3 meses antes do início", "prazo_tipico": "2 a 3 meses antes do início das aulas", "inicio_aulas": "Setembro", "fonte": "vistos.mne.gov.pt", "url": "https://vistos.mne.gov.pt/"},
    {"pais": "ES", "rota": "Graduação (selectividad/EvAU e pré-inscrição)", "quando_abre": "Provas de maio a junho; pré-inscrição de junho a julho", "prazo_tipico": "Até julho (pré-inscrição em centros públicos)", "inicio_aulas": "Setembro", "fonte": "universidades.gob.es", "url": "https://www.universidades.gob.es/"},
    {"pais": "ES", "rota": "Transferência de expediente", "quando_abre": "Pré-inscrição de maio a junho; adjudicações em julho e setembro", "prazo_tipico": "Até junho (1ª adjudicação)", "inicio_aulas": "Setembro", "fonte": "universidades.gob.es", "url": "https://www.universidades.gob.es/"},
    {"pais": "ES", "rota": "Mestrado", "quando_abre": "Fevereiro a maio (1ª fase) e junho a setembro (2ª fase)", "prazo_tipico": "Até maio (1ª fase) e setembro (2ª fase)", "inicio_aulas": "Setembro ou outubro", "fonte": "upv.es", "url": "https://www.upv.es/"},
    {"pais": "ES", "rota": "Estudante estrangeiro (extracomunitário)", "quando_abre": "Março a junho para o ano letivo seguinte; chamadas extras em agosto e setembro", "prazo_tipico": "Até junho (1ª convocatória)", "inicio_aulas": "Setembro", "fonte": "universidades.gob.es", "url": "https://www.universidades.gob.es/"},
    {"pais": "ES", "rota": "Visto de estudios", "quando_abre": "Após a carta de aceite; consulado aceita pedidos com 60 a 90 dias de antecedência", "prazo_tipico": "60 a 90 dias antes do início das aulas", "inicio_aulas": "Setembro", "fonte": "exteriores.gob.es", "url": "https://www.exteriores.gob.es/"},
    {"pais": "DE", "rota": "Semestre de inverno (outubro) — principal intake", "quando_abre": "Candidaturas de março a 15 de julho (alguns cursos até 31 de maio)", "prazo_tipico": "15 de julho (semestre de inverno)", "inicio_aulas": "Outubro", "fonte": "study-in-germany.de", "url": "https://www.study-in-germany.de/en/"},
    {"pais": "DE", "rota": "Semestre de verão (abril)", "quando_abre": "Candidaturas de novembro a 15 de janeiro", "prazo_tipico": "15 de janeiro (semestre de verão)", "inicio_aulas": "Abril", "fonte": "study-in-germany.de", "url": "https://www.study-in-germany.de/en/"},
    {"pais": "DE", "rota": "Transferência e reconhecimento de créditos", "quando_abre": "Durante o ano, dentro dos prazos do semestre de destino", "prazo_tipico": "Até 31 de agosto (inverno) e 28 de fevereiro (verão)", "inicio_aulas": "Outubro ou abril", "fonte": "anabin.de", "url": "https://www.anabin.kmk.org/"},
    {"pais": "DE", "rota": "Visto de estudante", "quando_abre": "Após a carta de aceite; marcação no consulado com 3 a 6 meses de antecedência", "prazo_tipico": "3 a 6 meses antes do início das aulas", "inicio_aulas": "Outubro", "fonte": "auswaertiges-amt.de", "url": "https://www.auswaertiges-amt.de/"},
    {"pais": "FR", "rota": "Licenciatura (Parcoursup)", "quando_abre": "Janeiro a março; resultados de junho a julho", "prazo_tipico": "Meados de março", "inicio_aulas": "Setembro", "fonte": "parcoursup.fr", "url": "https://www.parcoursup.fr/"},
    {"pais": "FR", "rota": "Mestrado (Mon Master)", "quando_abre": "Fevereiro a março; fase complementar de junho a setembro", "prazo_tipico": "Meados de março", "inicio_aulas": "Setembro", "fonte": "monmaster.gouv.fr", "url": "https://monmaster.gouv.fr/"},
    {"pais": "FR", "rota": "Estudante estrangeiro (Campus France Études en France)", "quando_abre": "Outubro a dezembro (campanha de inverno) e fevereiro a abril (campanha de verão)", "prazo_tipico": "Até dezembro (campanha de inverno)", "inicio_aulas": "Setembro", "fonte": "campusfrance.org", "url": "https://www.campusfrance.org/en"},
    {"pais": "UK", "rota": "Graduação (UCAS)", "quando_abre": "Setembro a novembro (curso geral), 15 de outubro para medicina, até junho para vagas remanescentes", "prazo_tipico": "Janeiro (principal); 15 de outubro para medicina", "inicio_aulas": "Setembro", "fonte": "ucas.com", "url": "https://www.ucas.com/"},
    {"pais": "UK", "rota": "Pós-graduação (mestrado)", "quando_abre": "Dezembro a junho; muitos programas recebem candidaturas até julho", "prazo_tipico": "Até junho, conforme programa", "inicio_aulas": "Setembro ou janeiro", "fonte": "gov.uk", "url": "https://www.gov.uk/student-visa"},
    {"pais": "UK", "rota": "Chevening", "quando_abre": "Agosto a novembro (ciclo do ano seguinte)", "prazo_tipico": "Início de novembro", "inicio_aulas": "Setembro", "fonte": "chevening.org", "url": "https://www.chevening.org/"},
    {"pais": "UK", "rota": "Student visa", "quando_abre": "Até 6 meses antes do início do curso (após recibir o CAS)", "prazo_tipico": "3 meses antes do início do curso", "inicio_aulas": "Setembro ou janeiro", "fonte": "gov.uk", "url": "https://www.gov.uk/student-visa"},
    {"pais": "IE", "rota": "Graduação (CAO)", "quando_abre": "Janeiro a maio (change of mind em maio); resultados em agosto", "prazo_tipico": "1 de maio (alteração de preferências até 1 de julho)", "inicio_aulas": "Setembro", "fonte": "cao.ie", "url": "https://www.cao.ie/"},
    {"pais": "IE", "rota": "Pós-graduação", "quando_abre": "Dezembro a junho, conforme programa", "prazo_tipico": "Até junho", "inicio_aulas": "Setembro", "fonte": "educationinireland.com", "url": "https://www.educationinireland.com/en/"},
    {"pais": "NL", "rota": "Mestrado para não-UE", "quando_abre": "Outubro a 15 de janeiro (numerus fixus) e até abril ou maio para outros programas", "prazo_tipico": "15 de janeiro (numerus fixus)", "inicio_aulas": "Setembro", "fonte": "studyinnl.nl", "url": "https://www.studyinnl.nl/"},
    {"pais": "NL", "rota": "Pre-master", "quando_abre": "Fevereiro a maio", "prazo_tipico": "Até maio", "inicio_aulas": "Setembro", "fonte": "studyinnl.nl", "url": "https://www.studyinnl.nl/"},
    {"pais": "AT", "rota": "Semestre de inverno", "quando_abre": "Fevereiro a maio (geralmente 1 de março a 31 de maio)", "prazo_tipico": "31 de maio ou 15 de maio conforme universidade", "inicio_aulas": "Outubro", "fonte": "studyinaustria.at", "url": "https://studyinaustria.at/"},
    {"pais": "AT", "rota": "Semestre de verão", "quando_abre": "Novembro a 15 de janeiro", "prazo_tipico": "15 de janeiro", "inicio_aulas": "Março", "fonte": "studyinaustria.at", "url": "https://studyinaustria.at/"},
    {"pais": "CH", "rota": "Bachelor (outono)", "quando_abre": "Até 30 de abril (ou 15 de abril para candidatos com visto)", "prazo_tipico": "30 de abril", "inicio_aulas": "Setembro", "fonte": "swissuniversities.ch", "url": "https://www.swissuniversities.ch/en/"},
    {"pais": "CH", "rota": "Mestrado", "quando_abre": "Fevereiro a maio (outono) e novembro a 31 de janeiro (primavera)", "prazo_tipico": "Até 30 de abril (outono)", "inicio_aulas": "Setembro ou fevereiro", "fonte": "swissuniversities.ch", "url": "https://www.swissuniversities.ch/en/"},
    {"pais": "SE", "rota": "Admissão para não-UE (outono)", "quando_abre": "Outubro a 15 de janeiro (University Admissions)", "prazo_tipico": "15 de janeiro", "inicio_aulas": "Agosto ou setembro", "fonte": "universityadmissions.se", "url": "https://www.universityadmissions.se/"},
    {"pais": "SE", "rota": "Admissão (primavera)", "quando_abre": "Agosto a outubro", "prazo_tipico": "Até outubro", "inicio_aulas": "Janeiro", "fonte": "universityadmissions.se", "url": "https://www.universityadmissions.se/"},
    {"pais": "SE", "rota": "Swedish Institute (SISGP)", "quando_abre": "Janeiro a fevereiro", "prazo_tipico": "Até fevereiro", "inicio_aulas": "Agosto ou setembro", "fonte": "si.se", "url": "https://si.se/en/"},
    {"pais": "NO", "rota": "Quota Scheme (graduação)", "quando_abre": "Dezembro a 1 de março (algumas instituições até 15 de abril)", "prazo_tipico": "1 de março", "inicio_aulas": "Agosto", "fonte": "uhr.no", "url": "https://www.uhr.no/en/"},
    {"pais": "FI", "rota": "Candidatura conjunta (graduação)", "quando_abre": "Janeiro (8 a 22 de janeiro)", "prazo_tipico": "22 de janeiro", "inicio_aulas": "Agosto ou setembro", "fonte": "studyinfo.fi", "url": "https://studyinfo.fi/"},
    {"pais": "FI", "rota": "Programas em inglês (mestrado)", "quando_abre": "Dezembro a março, conforme universidade", "prazo_tipico": "Até março", "inicio_aulas": "Agosto", "fonte": "studyinfinland.fi", "url": "https://www.studyinfinland.fi/"},
    {"pais": "DK", "rota": "Admissão (graduação e mestrado)", "quando_abre": "Fevereiro a 15 de março (quota 2 para não-UE)", "prazo_tipico": "15 de março", "inicio_aulas": "Agosto ou setembro", "fonte": "optagelse.dk", "url": "https://www.optagelse.dk/"},
    {"pais": "IT", "rota": "Pré-inscrição Universitaly (mestrado)", "quando_abre": "Abril a setembro (para o ano letivo seguinte)", "prazo_tipico": "Até julho (1º ano)", "inicio_aulas": "Setembro ou novembro", "fonte": "studiare-in-italia.it", "url": "https://www.studiare-in-italia.it/"},
    {"pais": "IT", "rota": "Transferência de estudos", "quando_abre": "Junho a setembro (para o 1º semestre)", "prazo_tipico": "Até setembro", "inicio_aulas": "Outubro", "fonte": "mur.gov.it", "url": "https://www.mur.gov.it/"},
    {"pais": "PL", "rota": "Admissão (IRK)", "quando_abre": "Fevereiro a maio (1ª rodada) e julho a setembro (2ª rodada)", "prazo_tipico": "Até maio (1ª rodada)", "inicio_aulas": "Outubro", "fonte": "irk.msz.gov.pl", "url": "https://irk.msz.gov.pl/"},
    {"pais": "HU", "rota": "Stipendium Hungaricum", "quando_abre": "Novembro a 15 de janeiro", "prazo_tipico": "15 de janeiro", "inicio_aulas": "Setembro", "fonte": "stipendiumhungaricum.hu", "url": "https://stipendiumhungaricum.hu/"},
    {"pais": "HU", "rota": "Admissão nas universidades", "quando_abre": "Fevereiro a maio", "prazo_tipico": "Até maio", "inicio_aulas": "Setembro", "fonte": "felvi.hu", "url": "https://www.felvi.hu/"},
    {"pais": "CZ", "rota": "Semestre de inverno", "quando_abre": "Fevereiro a maio", "prazo_tipico": "Até 30 de abril", "inicio_aulas": "Setembro", "fonte": "msmt.cz", "url": "https://www.msmt.cz/"},
    {"pais": "CZ", "rota": "Semestre de verão", "quando_abre": "Outubro a novembro", "prazo_tipico": "Até novembro", "inicio_aulas": "Fevereiro", "fonte": "msmt.cz", "url": "https://www.msmt.cz/"},
    {"pais": "HR", "rota": "Upisi (admissão)", "quando_abre": "Junho a julho (resultados em agosto)", "prazo_tipico": "Até julho", "inicio_aulas": "Outubro", "fonte": "skup.hr", "url": "https://www.skup.hr/"},
    {"pais": "EE", "rota": "Admissão (outono)", "quando_abre": "Fevereiro a junho (algumas até 1 de agosto)", "prazo_tipico": "Até junho", "inicio_aulas": "Agosto ou setembro", "fonte": "haridus.ee", "url": "https://www.haridus.ee/en"},
    {"pais": "LV", "rota": "Admissão (outono)", "quando_abre": "Fevereiro a junho", "prazo_tipico": "Até junho", "inicio_aulas": "Setembro", "fonte": "llu.lv", "url": "https://www.llu.lv/en/"},
    {"pais": "LT", "rota": "Admissão (outono)", "quando_abre": "Fevereiro a junho", "prazo_tipico": "Até junho", "inicio_aulas": "Setembro", "fonte": "ktu.edu", "url": "https://en.ktu.edu/"},
    {"pais": "GR", "rota": "Admissão (universidades públicas)", "quando_abre": "Maio a junho (resultados em setembro)", "prazo_tipico": "Até junho", "inicio_aulas": "Setembro", "fonte": "minedu.gov.gr", "url": "https://www.minedu.gov.gr/"},
    {"pais": "RO", "rota": "Admitere (licenciatura)", "quando_abre": "Julho a agosto (resultados em setembro)", "prazo_tipico": "Até agosto", "inicio_aulas": "Outubro", "fonte": "edu.ro", "url": "https://edu.ro/"},
    {"pais": "UE (todos)", "rota": "Erasmus Mundus Joint Masters", "quando_abre": "Outubro a janeiro (maioria dos programas) e fevereiro a maio em alguns", "prazo_tipico": "Até janeiro", "inicio_aulas": "Agosto ou setembro", "fonte": "erasmus-plus.ec.europa.eu", "url": "https://erasmus-plus.ec.europa.eu/opportunities/erasmus-mundus-joint-masters"},
    {"pais": "DE", "rota": "DAAD (semestre de inverno)", "quando_abre": "Maio a julho (muitos programas até 15 de julho)", "prazo_tipico": "15 de julho", "inicio_aulas": "Outubro", "fonte": "daad.de", "url": "https://www.daad.de/en/"},
    {"pais": "FR", "rota": "Bolsa Eiffel", "quando_abre": "Dezembro a janeiro (para o ano letivo de setembro)", "prazo_tipico": "Até janeiro", "inicio_aulas": "Setembro", "fonte": "campusfrance.org", "url": "https://www.campusfrance.org/en"},
    {"pais": "PT", "rota": "Bolsas FCT (doutoramento e investigação)", "quando_abre": "Concursos abertos continuamente durante o ano", "prazo_tipico": "Conforme cada concurso", "inicio_aulas": "Conforme projeto", "fonte": "fct.pt", "url": "https://www.fct.pt/bolsas/"},
    {"pais": "UE (todos)", "rota": "Marie Skłodowska-Curie (doutorado)", "quando_abre": "Durante todo o ano, conforme a publicação das vagas", "prazo_tipico": "Conforme cada vaga", "inicio_aulas": "Conforme projeto", "fonte": "research-and-innovation.ec.europa.eu", "url": "https://research-and-innovation.ec.europa.eu/funding/funding-and-tenders"},
]

MES_A_MES = [
    {"mes": "Janeiro", "eventos": "UCAS (até janeiro); MonMaster e Parcoursup (FR); DAAD semestre de verão (15/01); University Admissions SE (15/01); Bolsa Eiffel (até janeiro); Quota Scheme NO (até 01/03); candidatura conjunta FI (8 a 22/01); Stipendium Hungaricum (15/01); bolsas europeias continuam"},
    {"mes": "Fevereiro", "eventos": "SISGP (SE) até fevereiro; Parcoursup/MonMaster (FR) até março; candidaturas de mestrado em Portugal (1ª fase); admissão na Irlanda (CAO); universidades públicas espanholas (mestrados); AT e CZ semestre de inverno; IRK Polônia (1ª rodada)"},
    {"mes": "Março", "eventos": "Quota Scheme NO (01/03); candidaturas de semestre de inverno na Alemanha (até julho); admissão AT (01/03 a 31/05); Campus France (campanha de verão até abril); programas em inglês na Finlândia; numerus fixus NL; DK (15/03); MonMaster (FR) até março"},
    {"mes": "Abril", "eventos": "Fim da candidatura conjunta da Finlândia; Universitaly (IT) abre; mestrados em Portugal (2ª fase em maio); bolsas DSU (IT); transferência de expediente em Espanha (pré-inscrição a junho); AGROCAMPUS (FR) e programas em inglês; graduação em Atenas (maio a junho)"},
    {"mes": "Maio", "eventos": "Semestre de inverno na Alemanha (até 15/07, muitos até 31/05); admissão AT (até 31/05); pré-inscrição de transferência em Espanha (até junho); mestrado em Portugal (2ª fase); DNS/DSU (IT); bolsas regionais francesas; resultados Parcoursup em junho"},
    {"mes": "Junho", "eventos": "Resultados Parcoursup (FR); graduação em Espanha (pré-inscrição até julho); admissão em HR, EE, LV, LT, RO (até junho/agosto); pós-graduação na Irlanda; candidaturas de mestrado no Reino Unido (até junho/julho); período de vistos de estudo (PL/ES/IE) para setembro"},
    {"mes": "Julho", "eventos": "Fim das candidaturas de semestre de inverno na Alemanha (15/07); resultados de graduação em Espanha e admissão em HR; matrículas em Portugal (2ª fase); vistos: maioria dos prazos para setembro; resultados de transferência em Espanha"},
    {"mes": "Agosto", "eventos": "Resultados de admissão na Irlanda e em Espanha; chamadas extras na Espanha (extracomunitários); resultados de graduação na Irlanda (CAO); resultados SISGP; período de vistos e matrículas; admissão de primavera na Suécia (até outubro)"},
    {"mes": "Setembro", "eventos": "Início das aulas em Portugal, Espanha, França, Reino Unido, Irlanda, Países Baixos, Itália, Alemanha (outubro); transferência e mudança de curso em Portugal (set-out); matrículas em toda a Europa; 2ª fase de mestrados em Espanha (até setembro)"},
    {"mes": "Outubro", "eventos": "Início das aulas na Alemanha (outubro); transferência em Portugal (até outubro); semestre de verão em CZ (até novembro); admissão de primavera na Suécia (ago-out); início das aulas em IT (nov); semestre de inverno no Reino Unido"},
    {"mes": "Novembro", "eventos": "Candidaturas de verão na Alemanha (até 15/01); semestre de verão em AT (15/01); Stipendium Hungaricum (até 15/01); semestre de verão em CZ; abertura das campanhas Campus France (inverno)"},
    {"mes": "Dezembro", "eventos": "Campanha de inverno Campus France (até dezembro); Quota Scheme NO (até 01/03); programas em inglês na Finlândia (até março); pós-graduação na Irlanda (até junho); férias acadêmicas com vistas à preparação de documentos"},
]


def _testar_portais() -> list:
    resultados = []
    for nome, url, obs in PORTAIS:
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


def coletar_universidades_publicas() -> dict:
    portais = _testar_portais()
    dados = {
        "ano_referencia": 2026,
        "portais_testados": portais,
        "universidades_publicas": UNIVERSIDADES_PUBLICAS,
        "calendario_editais": CALENDARIO_EDITAIS,
        "mes_a_mes": MES_A_MES,
    }
    caminho = salvar_json("universidades_publicas.json", dados)
    total = len(UNIVERSIDADES_PUBLICAS) + len(CALENDARIO_EDITAIS) + len(MES_A_MES)
    imprimir_resumo("universidades_publicas_bot", total, caminho, "online + base de referência")
    return dados


if __name__ == "__main__":
    coletar_universidades_publicas()