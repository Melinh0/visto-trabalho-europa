import json
import os
import re

from config import RAW_DIR
from traducao import traduzir_cargo, traduzir_curso
from utils import salvar_json, imprimir_resumo

ARQUIVOS_VAGAS = [
    "vagas_online.json",
    "vagas_portais_html.json",
    "vagas_consolidadas.json",
]

ARQUIVOS_CURSOS = [
    "cursos_stem.json",
    "upv_curriculos.json",
    "curriculos_outras.json",
]

EXIGE_SUPERIOR = [
    "studium", "universität", "universitat", "hochschule", "bachelor", "master",
    "diplom", "diplom-ing", "promotion", "promoviert", "abgeschlossenes studium",
    "formação superior", "formacao superior", "licenciatura", "licenciado",
    "universitário", "universitario", "grado universitario", "título universitario",
    "titulo universitario", "mestrado", "doutorado", "bacharelado", "m.sc",
    "b.sc", "ph.d", "candidato com", "com formação superior",
]

EXIGE_TECNICA = [
    "ausbildung", "berufsausbildung", "techniker", "technisch", "assistent",
    "assistant", "cta", "bta", "mta", "pta", "quereinsteiger", "ohne studium",
    "sem formação", "sem formacao", "bachiller", "fp ", "ciclo formativo",
    "técnico", "tecnico", "tecnólogo", "tecnologo", "certificado de aptidão",
    "berufserfahrung", "experiência profissional", "experiencia profissional",
    "vocaçao", "técnico de laboratório", "tecnico de laboratorio", "soldador",
    "operador", "mecânico", "mecanico", "eletrotécnico", "eletrotecnico",
]

EXIGE_ESTAGIO = [
    "praktikum", "werkstudent", "internship", "prácticas", "practicas",
    "estágio", "estagio", "trainee", "thesis", "tese", "monitoria",
]


PERFIL_VOCACIONAL = [
    "techniker", "technikerin", "technician", "assistent", "assistentin",
    "assistant", "cta", "bta", "mta", "pta", "laborant", "laborantin",
    "lab assistant", "laboratory assistant", "operador", "mecânico",
    "mecanico", "eletrotécnico", "eletrotecnico", "auxiliar", "helpdesk",
    "service desk", "suporte", "trainee", "praktikum", "werkstudent",
    "instalador", "técnico", "tecnico", "aushilfe", "azub i", "azubi",
    "probenhelfer", "laborhelfer", "field service", "apprentice",
]

PERFIL_SUPERIOR = [
    "cientista", "scientist", "engenheiro", "engineer", "ingenieur",
    "ingenieurin", "doutor", "phd", "pesquisador", "researcher",
    "wissenschaftlicher mitarbeiter", "wissenschaftliche mitarbeiterin",
    "professor", "biotechnologe", "biotechnologin", "chemiker",
    "biologe", "bioinformatiker", "naturwissenschaftler", "pharmazeut",
    "analista", "analyst", "architect", "arquiteto", "arquitecto",
]


def classificar_perfil(vaga: dict) -> str:
    cargo = (vaga.get("cargo") or "").lower()
    traducao = (vaga.get("cargo_pt") or "").lower()
    if any(t in cargo or t in traducao for t in PERFIL_VOCACIONAL):
        return "técnico ou vocacional"
    if any(t in cargo or t in traducao for t in PERFIL_SUPERIOR):
        return "nível superior"
    return "intermediário ou não especificado"


def _texto_completo(vaga: dict) -> str:
    campos = [
        vaga.get("cargo", ""),
        vaga.get("resumo", ""),
        vaga.get("ocupacao_classificada", ""),
        vaga.get("perfil", "") if isinstance(vaga.get("perfil"), str) else "",
    ]
    return " ".join(str(c) for c in campos if c).lower()


def classificar_exigencia(vaga: dict) -> str:
    texto = _texto_completo(vaga)
    if any(t in texto for t in EXIGE_SUPERIOR):
        return "superior declarado"
    if any(t in texto for t in EXIGE_TECNICA):
        return "técnica ou experiência profissional"
    if any(t in texto for t in EXIGE_ESTAGIO):
        return "estágio"
    return "não informado no anúncio"


def _processar_vagas(nome: str) -> int:
    caminho = os.path.join(RAW_DIR, nome)
    if not os.path.exists(caminho):
        return 0
    with open(caminho, encoding="utf-8") as f:
        vagas = json.load(f)
    if not isinstance(vagas, list):
        return 0
    alteradas = 0
    for vaga in vagas:
        if not isinstance(vaga, dict):
            continue
        cargo = vaga.get("cargo", "")
        if not cargo:
            continue
        if vaga.get("cargo_pt") != traduzir_cargo(cargo):
            vaga["cargo_pt"] = traduzir_cargo(cargo)
            alteradas += 1
        exigencia = classificar_exigencia(vaga)
        if vaga.get("exigencia_formacao") != exigencia:
            vaga["exigencia_formacao"] = exigencia
            alteradas += 1
        perfil = classificar_perfil(vaga)
        if vaga.get("perfil_cargo") != perfil:
            vaga["perfil_cargo"] = perfil
            alteradas += 1
    if alteradas:
        salvar_json(nome, vagas)
    return alteradas


def _processar_cursos(nome: str) -> int:
    caminho = os.path.join(RAW_DIR, nome)
    if not os.path.exists(caminho):
        return 0
    with open(caminho, encoding="utf-8") as f:
        dados = json.load(f)
    cursos = dados.get("cursos", []) if isinstance(dados, dict) else []
    alteradas = 0
    for curso in cursos:
        if not isinstance(curso, dict):
            continue
        nome_curso = curso.get("curso") or curso.get("nome") or ""
        if not nome_curso:
            continue
        traducao = traduzir_curso(nome_curso)
        if traducao and curso.get("curso_pt") != traducao:
            curso["curso_pt"] = traducao
            alteradas += 1
    if alteradas:
        salvar_json(nome, dados)
    return alteradas


def _traduzir_grades(cursos: list) -> int:
    alteradas = 0
    for curso in cursos:
        if not isinstance(curso, dict):
            continue
        for ano in curso.get("anos", []):
            for disciplina in ano.get("disciplinas", []):
                if not isinstance(disciplina, dict):
                    continue
                nome = disciplina.get("nome", "")
                if not nome:
                    continue
                traduzido = re.sub(
                    r"\((.*?)\)$",
                    lambda m: "(" + m.group(1) + ")",
                    nome,
                )
                if disciplina.get("nome_pt") != traduzido:
                    disciplina["nome_pt"] = traduzido
                    alteradas += 1
    return alteradas


ARQUIVOS_PROGRAMAS = [
    "bolsas_pos.json",
    "ingresso_graduados.json",
    "academico.json",
]


def _processar_programas(nome: str) -> int:
    caminho = os.path.join(RAW_DIR, nome)
    if not os.path.exists(caminho):
        return 0
    with open(caminho, encoding="utf-8") as f:
        dados = json.load(f)
    registros = []
    if isinstance(dados, dict):
        for chave in ("programas", "universidades", "universidades_publicas"):
            if isinstance(dados.get(chave), list):
                registros = dados[chave]
                alvo = (nome, chave)
                break
    alteradas = 0
    for registro in registros:
        if not isinstance(registro, dict):
            continue
        nome_local = registro.get("programa") or registro.get("curso") or registro.get("nome") or ""
        if not nome_local:
            continue
        traducao = traduzir_curso(nome_local)
        if traducao and registro.get("programa_pt") != traducao:
            registro["programa_pt"] = traducao
            alteradas += 1
    if alteradas:
        salvar_json(nome, dados)
    return alteradas


def executar() -> dict:
    total_vagas = 0
    for nome in ARQUIVOS_VAGAS:
        total_vagas += _processar_vagas(nome)

    total_cursos = 0
    for nome in ARQUIVOS_CURSOS:
        total_cursos += _processar_cursos(nome)
    for nome in ARQUIVOS_PROGRAMAS:
        total_cursos += _processar_programas(nome)

    grades = 0
    for nome in ("upv_curriculos.json", "curriculos_outras.json"):
        caminho = os.path.join(RAW_DIR, nome)
        if not os.path.exists(caminho):
            continue
        with open(caminho, encoding="utf-8") as f:
            dados = json.load(f)
        cursos = dados.get("cursos", []) if isinstance(dados, dict) else []
        alteradas = _traduzir_grades(cursos)
        if alteradas:
            salvar_json(nome, dados)
        grades += alteradas

    resumo = {
        "vagas_traduzidas": total_vagas,
        "cursos_traduzidos": total_cursos,
        "disciplinas_marcadas": grades,
    }
    imprimir_resumo(
        "traduzir_bot",
        total_vagas + total_cursos,
        "data/raw",
        "nomes em português e exigência de formação aplicados",
    )
    return resumo


if __name__ == "__main__":
    executar()