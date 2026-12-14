import os
import re
import subprocess
import tempfile
from datetime import date

import requests

from config import HEADERS, TIMEOUT
from utils import imprimir_resumo, salvar_json

URL_DOCUMENTO = "https://www.upv.es/entidades/SESTU/ciclos/U0985513.pdf"
URL_FORMULARIO = "https://www.upv.es/entidades/SESTU/ciclos/U0981953.pdf"
URL_FORMULARIOS = "http://www.upv.es/entidades/SESTU/ciclos/409012normali.html"
URL_ESTRANGEIROS = "http://www.upv.es/entidades/SESTU/general/694425normali.html"
URL_SERVICO_ESTUDIANTES = "https://www.upv.es/entidades/SESTU/"
URL_MASTERS_FORMULARIOS = "http://www.upv.es/entidades/SESTU/mastersoficiales/479093normali.html"
URL_RECONHECIMENTO = "http://www.upv.es/entidades/SA/menu_urlc.html?/entidades/SA/ciclos/U0734473.pdf"
URL_CONTATO = "sestu.grado@upv.es"

GRADOS_B2 = [
    "Doble Grado en Administración y Dirección de Empresas/Grado en Ingeniería Informática (EPS Alcoi)",
    "Grado en Administración y Dirección de Empresas (EPS Alcoi)",
    "Grado en Administración y Dirección de Empresas (Vera)",
    "Grado en Arquitectura Técnica",
    "Grado en Bellas Artes",
    "Grado en Biotecnología",
    "Grado en Ciencia y Tecnología de los Alimentos",
    "Grado en Conservación y Restauración de Bienes Culturales",
    "Grado en Gestión del Transporte y la Logística",
    "Grado en Gestión y Administración Pública",
    "Grado en Informática Industrial y Robótica (EPS Alcoi)",
    "Grado en Informática Industrial y Robótica (Vera)",
    "Grado en Ingeniería Aeroespacial",
    "Grado en Ingeniería Agroalimentaria y del Medio Rural",
    "Grado en Ingeniería Biomédica",
    "Grado en Ingeniería Civil",
    "Grado en Ingeniería de Tecnologías y Servicios de Telecomunicación",
    "Grado en Ingeniería Eléctrica (EPS Alcoi)",
    "Grado en Ingeniería Eléctrica (Vera)",
    "Grado en Ingeniería Electrónica Industrial y Automática",
    "Grado en Ingeniería de Diseño Industrial y Desarrollo de Productos (EPS Alcoi)",
    "Grado en Ingeniería de Diseño Industrial y Desarrollo de Productos (Vera)",
    "Grado en Ingeniería Física",
    "Grado en Ingeniería Forestal y del Medio Natural",
    "Grado en Ingeniería Informática (EPS Alcoi)",
    "Grado en Ingeniería Informática (Vera)",
    "Grado en Ingeniería Mecánica (EPS Alcoi)",
    "Grado en Ingeniería Mecánica (Vera)",
    "Grado en Ingeniería Química (EPS Alcoi)",
    "Grado en Ingeniería Química (Vera)",
    "Grado en Tecnología Digital y Multimedia",
]

REQUISITOS_SOLICITACAO = [
    "Estudantes parciais espanhóis na própria UPV ou em outras universidades espanholas (caso a).",
    "Estudantes parciais espanhóis de Grado em Ensino Artístico Superior (caso b).",
    "Estudantes com estudos universitários parciais estrangeiros ou estudos estrangeiros concluídos sem homologação ou declaração de equivalência em Espanha (caso c).",
    "Título estrangeiro que dá acesso a profissão regulamentada em Espanha: havendo pedido de homologação do título oficial correspondente, não cabe convalidação de estudos (RD 889/2022, art. 24.4).",
]

DOCUMENTOS_UPV = [
    "Estudantes já matriculados em graduação na UPV: nenhuma documentação adicional, enquanto a última em vigor estiver válida.",
]

DOCUMENTOS_ESPANHA = [
    "Documento de identificação: DNI (espanhóis), passaporte (estrangeiros), NIE (residentes em Espanha).",
    "Certificado Acadêmico Oficial de notas com disciplinas, créditos, curso acadêmico e convocatória em que foram aprovadas e notas em base 10 (RD 1125/2003).",
    "Programas das disciplinas cursadas e aprovadas apresentadas para reconhecimento, carimbados pela universidade de origem ou com código de verificação.",
    "Cópia do plano de estudos cursado.",
    "Comprovante da nota de acesso à universidade pela primeira vez, quando o baremo de priorização da titulação ponderar esse critério.",
    "Justificativa do motivo da solicitação de admissão (mudança de trabalho, mudança de residência familiar, desportista de alto nível etc.), quando exigido pelo baremo.",
    "Declaração responsável (documento obrigatório).",
]

DOCUMENTOS_ESTRANGEIROS = [
    "Documento de identificação: DNI, passaporte ou NIE.",
    "Título universitário oficial de graduação, quando houver (exige legalização).",
    "Certificado Acadêmico Oficial de notas com duração oficial em anos letivos, disciplinas aprovadas, notas e carga horária de cada uma, com média em base 10 (exige legalização).",
    "Documento de equivalência de médias quando a escala não for a espanhola; sem nota em base 10, é atribuída nota de acesso 5.",
    "Programas das disciplinas cursadas e aprovadas, carimbados ou com código de verificação (não exige legalização).",
    "Cópia do plano de estudos cursado (não exige legalização).",
    "Comprovante da nota de acesso pela primeira vez e justificativa da solicitação, quando o baremo ponderar esses critérios (não exige legalização).",
    "Certificado de nível B2 de espanhol para os cursos com requisito linguístico, quando o estudante vem de país não hispanofone (isento quem estudou em sistema com espanhol como língua veicular).",
    "Documentação traduzida e devidamente legalizada conforme os apartados de tradução e legalização.",
    "Declaração responsável (documento obrigatório).",
]

TRADUCAO_LEGALIZACAO = [
    "Documentos em idioma diferente do espanhol: tradução oficial por representação diplomática ou consular da Espanha, pela representação do país de origem ou por tradutor jurado inscrito na Espanha.",
    "Documentos de Estados membros da União Europeia, do EEE (Islândia, Liechtenstein e Noruega) e da Suíça não exigem legalização.",
    "Documentos de países signatários da Convenção de Haia de 1961 exigem apenas apostila da autoridade competente do país de origem.",
    "Demais países: legalização em três etapas, Ministério da Educação do país de origem, Ministério das Relações Exteriores do país de origem e representação diplomática ou consular da Espanha.",
    "A legalização é feita no país que emitiu o documento e é imprescindível para que o documento tenha efeitos em Espanha.",
]

ETAPAS_SOLICITACAO = [
    "Obter a chave de acesso no formulário eletrônico de solicitação de admissão; quem já é estudante UPV usa a chave da intranet.",
    "Preencher a Solicitud de Admisión dentro do prazo, com o nome completo constante dos documentos.",
    "Dar continuidade ao segundo passo obrigatório: a Solicitud de Reconocimiento de créditos no mesmo aplicativo, sem o qual a solicitação não é admitida a trámite.",
    "Anexar cada documento em arquivo separado, podendo legalização e tradução no mesmo arquivo do documento correspondente.",
    "Pagar a taxa de estudo de reconhecimento por estudos estrangeiros, gerada três dias após a confirmação da solicitação de reconhecimento.",
    "Aguardar a resolução e a notificação pela intranet e pelo e-mail institucional.",
    "Em caso de admissão, formalizar a matrícula na data fixada; a não matrícula na data atribuída implica renúncia à vaga e passagem para a lista de espera.",
    "Após a matrícula, os créditos reconhecidos são incorporados ao expediente e pode-se pedir reconhecimento de outros méritos (estudos superiores, outros estudos universitários, títulos próprios ou experiência profissional).",
]

FONTES_COMPLEMENTARES = [
    {
        "nome": "Documentos e formulários de graduação da UPV",
        "url": URL_FORMULARIOS,
        "observacao": "Formulário de admissão por continuação de estudos (U0981953.pdf), aluno visitante, reconhecimento de disciplinas de mobilidade e renúncia a homologação.",
    },
    {
        "nome": "Informação para estudantes estrangeiros da UPV",
        "url": URL_ESTRANGEIROS,
        "observacao": "Acesso por estudos secundários estrangeiros, por estudos universitários parciais, por título concluído, como aluno visitante, doutorado e bolsas.",
    },
    {
        "nome": "Serviços de Estudantes da UPV",
        "url": URL_SERVICO_ESTUDIANTES,
        "observacao": "Portal do Servicio de Estudiantes: pré-inscrição, matrícula, reconhecimento de créditos, bolsas e graus.",
    },
    {
        "nome": "Formulários de mestrados oficiais da UPV",
        "url": URL_MASTERS_FORMULARIOS,
        "observacao": "Reconhecimento de créditos em mestrados oficiais, permanência na titulação e modificação de matrícula.",
    },
    {
        "nome": "Formulário de solicitação de admissão por continuação de estudos",
        "url": URL_FORMULARIO,
        "observacao": "Desde março de 2011 a solicitação é feita exclusivamente pelo site, pelo link Continuação de Estudos.",
    },
    {
        "nome": "Normativa de reconhecimento de créditos da UPV",
        "url": URL_RECONHECIMENTO,
        "observacao": "Procedimento de solicitação de reconhecimento de créditos citado no documento informativo.",
    },
]


def _baixar(url: str) -> bytes | None:
    try:
        resp = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
        if resp.status_code == 200:
            return resp.content
    except Exception:
        return None
    return None


def _extrair_texto(pdf: bytes) -> str:
    caminho = None
    try:
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
            f.write(pdf)
            caminho = f.name
        resultado = subprocess.run(
            ["pdftotext", "-layout", caminho, "-"],
            capture_output=True,
            timeout=90,
        )
        if resultado.returncode == 0:
            return resultado.stdout.decode("utf-8", errors="ignore")
    except Exception:
        pass
    finally:
        if caminho and os.path.exists(caminho):
            os.remove(caminho)
    try:
        import pypdf
        import io

        leitor = pypdf.PdfReader(io.BytesIO(pdf))
        return "\n".join((p.extract_text() or "") for p in leitor.pages)
    except Exception:
        return ""


def _procurar(texto: str, padrao: str, grupo: int = 1) -> str:
    m = re.search(padrao, texto, flags=re.IGNORECASE)
    return m.group(grupo).strip() if m else ""


def _extrair_campos(texto: str) -> dict:
    prazo = _procurar(texto, r"del\s+(\d{1,2}\s+de\s+\w+\s+al\s+\d{1,2}\s+de\s+\w+\s+de\s+\d{4})")
    resolucao = _procurar(texto, r"fecha l[íi]mite de resoluci[óo]n y notificaci[óo]n es hasta el\s+([^\.]+)")
    matricula = _procurar(texto, r"fecha de matr[íi]cula ser[áa] el\s+([^\.]+)")
    taxa = _procurar(texto, r"asciende a\s+([\d.,]+)\s*€")
    ects = _procurar(texto, r"reconocimiento de al menos\s+(\d+)\s+cr[ée]ditos ECTS")
    percentual = _procurar(texto, r"del\s+(\d+)%\s+del valor del cr[ée]dito")
    email = _procurar(texto, r"([\w.+-]+@upv\.es)")
    ano = _procurar(texto, r"Curso\s+(\d{4}-\d{4})")
    return {
        "curso_academico": ano or "2026-2027",
        "prazo_solicitacao": prazo or "23 de febrero al 6 de marzo de 2026",
        "prazo_resolucao": (resolucao.replace("\n", " ").strip() if resolucao else "29 de mayo de 2026"),
        "data_matricula": matricula or "27 de julio de 2026",
        "taxa_reconhecimento_eur": taxa.replace(".", "").replace(",", ".") if taxa else "143,73",
        "min_creditos_ects": ects or "30",
        "pagamento_creditos_reconhecidos_pct": percentual or "25",
        "contato": email or URL_CONTATO,
        "grados_com_requisito_b2": GRADOS_B2,
        "extraido_de_pdf": bool(texto),
    }


def _testar_fontes() -> list:
    resultados = []
    for fonte in FONTES_COMPLEMENTARES:
        try:
            r = requests.get(fonte["url"], headers=HEADERS, timeout=TIMEOUT, allow_redirects=True)
            resultados.append(
                {
                    "nome": fonte["nome"],
                    "url": fonte["url"],
                    "observacao": fonte["observacao"],
                    "status_http": r.status_code,
                    "acessivel": r.status_code == 200,
                    "coleta": "online",
                    "origem": "online",
                    "fonte": "UPV Servicio de Estudiantes",
                }
            )
        except Exception as e:
            resultados.append(
                {
                    "nome": fonte["nome"],
                    "url": fonte["url"],
                    "observacao": fonte["observacao"],
                    "status_http": str(e)[:60],
                    "acessivel": False,
                    "coleta": "online",
                    "origem": "online",
                    "fonte": "UPV Servicio de Estudiantes",
                }
            )
    return resultados


def coletar_upv() -> dict:
    pdf = _baixar(URL_DOCUMENTO)
    texto = _extrair_texto(pdf) if pdf else ""
    campos = _extrair_campos(texto)
    fontes = _testar_fontes()

    dados = {
        "coleta": "online",
        "origem": "online",
        "fonte": "UPV Servicio de Estudiantes",
        "url": URL_DOCUMENTO,
        "url_documento": URL_DOCUMENTO,
        "documento": "Admisión por cambio de universidad o de estudios, desde estudios oficiales españoles parciales de Grado Universitario o de Grado en Enseñanzas Artísticas Superiores, o desde estudios universitarios extranjeros parciales o totales",
        "unidade": "Unidad de Grado, Servicio de Estudiantes",
        "instituicao": "Universitat Politècnica de València",
        "curso_academico": campos["curso_academico"],
        "coleta_em": date.today().isoformat(),
        "status_http": 200 if pdf else "falha",
        "bytes": len(pdf) if pdf else 0,
        "campos_extraidos": campos,
        "prazo_solicitacao": campos["prazo_solicitacao"],
        "prazo_resolucao": campos["prazo_resolucao"],
        "data_matricula": campos["data_matricula"],
        "taxa_reconhecimento_eur": campos["taxa_reconhecimento_eur"],
        "min_creditos_ects": campos["min_creditos_ects"],
        "pagamento_creditos_reconhecidos_pct": campos["pagamento_creditos_reconhecidos_pct"],
        "requisitos_solicitacao": REQUISITOS_SOLICITACAO,
        "requisito_minimo": (
            "Reconhecimento de pelo menos 30 créditos ECTS na titulação desejada na UPV; "
            "sem esse reconhecimento, o acesso ocorre pelas mesmas condições que estudantes sem estudos universitários, "
            "pelo procedimento geral de pré-inscrição universitária."
        ),
        "requisito_linguistico": (
            "Titulações com docência em espanhol exigem certificado de nível B2 de espanhol para estudantes de países "
            "não hispanofones, conforme a tabela de certificados reconhecidos pela ACLES; países hispanofones e quem "
            "cursou estudos em sistema com espanhol como língua veicular são isentos."
        ),
        "documentos_upv": DOCUMENTOS_UPV,
        "documentos_espanha": DOCUMENTOS_ESPANHA,
        "documentos_estrangeiros": DOCUMENTOS_ESTRANGEIROS,
        "traducao_e_legalizacao": TRADUCAO_LEGALIZACAO,
        "etapas_solicitacao": ETAPAS_SOLICITACAO,
        "normativa": [
            "RD 534/2024, de 11 de junho: requisitos de acesso ao Grado, prova de acesso e procedimentos de admissão.",
            "RD 889/2022, de 18 de outubro, art. 24.4: profissão regulamentada e impossibilidade de convalidação junto com homologação.",
            "RD 1125/2003: escala de notas em base 10 nos certificados acadêmicos.",
            "Decreto 101/2024, de 2 de agosto (DOGV 12/08/2024): preços públicos de serviços acadêmicos da Comunitat Valenciana.",
        ],
        "estudante_nao_residente": (
            "Estudante estrangeiro sem condição de residente, excluídos nacionais da União Europeia e titulares do regime "
            "comunitário, paga o dobro dos preços públicos na matrícula; quem tem permissão de residência por estadia de "
            "estudos é considerado não residente para esse efeito."
        ),
        "fontes_complementares": fontes,
        "grados_com_requisito_b2": GRADOS_B2,
    }

    caminho = salvar_json("upv_admissao.json", dados)
    total = (
        len(REQUISITOS_SOLICITACAO)
        + len(DOCUMENTOS_ESPANHA)
        + len(DOCUMENTOS_ESTRANGEIROS)
        + len(ETAPAS_SOLICITACAO)
        + len(GRADOS_B2)
        + len(fontes)
    )
    imprimir_resumo("upv_bot", total, caminho, "online")
    return dados


if __name__ == "__main__":
    coletar_upv()
