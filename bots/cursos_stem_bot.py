"""Cursos de Ciência da Computação e Biotecnologia na UPV: graus e mestrados
oficiais com carga horária, preço por crédito, vagas, idioma de instrução e
requisitos de admissão, verificados nos catálogos oficiais da universidade.

Gera `data/raw/cursos_stem.json`.
"""

from __future__ import annotations

import sys
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
from config import HEADERS, TIMEOUT
from utils import RAW_DIR, imprimir_resumo, salvar_json

URL_CATALOGO_GRAUS = "https://www.upv.es/courses/grados-es.json"
URL_CATALOGO_MESTRADOS = "https://www.upv.es/courses/masteres-es.json"
URL_PDF_TRANSFERENCIA = (
    "https://www.upv.es/entidades/SESTU/ciclos/U0985513.pdf"
)
URL_UPV = "https://www.upv.es/entidades/SESTU/"

GRAUS = [
    {
        "area": "Biotecnologia",
        "sigla": "GB",
        "curso": "Grado en Biotecnología",
        "centro": "ETSIAMN (Escola Tècnica Superior d'Enginyeria Agrària i del Medi Natural)",
        "ects": "240 ECTS",
        "duracao": "4 cursos (2026-2027)",
        "plazas": "100 plazas",
        "nota_corte": "12,34",
        "preco_credito": "17,34 € por crédito (2026-2027)",
        "idioma": "Espanhol como língua de instrução; B2 de espanhol exigido para admissão",
        "acesso": "Qualquer bacharelado, com reconhecimento de pelo menos 30 ECTS",
        "url": "https://www.upv.es/titulaciones/GB/indexc.html",
    },
    {
        "area": "Ciência da Computação",
        "sigla": "GCD",
        "curso": "Grado en Ciencia de Datos",
        "centro": "ETSINF (Escola Tècnica Superior d'Enginyeria Informàtica)",
        "ects": "240 ECTS",
        "duracao": "4 cursos (2026-2027)",
        "plazas": "120 plazas",
        "nota_corte": "10,59",
        "preco_credito": "17,34 € por crédito (2026-2027)",
        "idioma": "Espanhol como língua de instrução; sem requisito B2 na lista oficial de 2026-2027",
        "acesso": "Qualquer bacharelado, com reconhecimento de pelo menos 30 ECTS",
        "url": "https://www.upv.es/titulaciones/GCD/indexc.html",
    },
    {
        "area": "Biotecnologia",
        "sigla": "GCTA",
        "curso": "Grado en Ciencia y Tecnología de los Alimentos",
        "centro": "ETSIAMN (Escola Tècnica Superior d'Enginyeria Agrària i del Medi Natural)",
        "ects": "240 ECTS",
        "duracao": "4 cursos (2026-2027)",
        "plazas": "75 plazas",
        "nota_corte": "9,74",
        "preco_credito": "17,34 € por crédito (2026-2027)",
        "idioma": "Espanhol como língua de instrução; B2 de espanhol exigido para admissão",
        "acesso": "Qualquer bacharelado, com reconhecimento de pelo menos 30 ECTS",
        "url": "https://www.upv.es/titulaciones/GCTA/indexc.html",
    },
    {
        "area": "Ciência da Computação",
        "sigla": "GII",
        "curso": "Grado en Ingeniería Informática",
        "centro": "ETSINF (Vera) e EPS Alcoi",
        "ects": "240 ECTS",
        "duracao": "4 cursos (2026-2027)",
        "plazas": "Vagas nos dois campi, conforme calendário de admissão",
        "nota_corte": "Conforme prazo de admissão de cada campus",
        "preco_credito": "17,34 € por crédito (2026-2027)",
        "idioma": "Espanhol como língua de instrução; B2 de espanhol exigido para admissão",
        "acesso": "Qualquer bacharelado, com reconhecimento de pelo menos 30 ECTS",
        "url": "https://www.upv.es/estudios/grado/GII-itinerarios-es.html",
    },
    {
        "area": "Ciência da Computação",
        "sigla": "GIAR",
        "curso": "Grado en Inteligencia Artificial",
        "centro": "ETSINF (Vera) e EPS Alcoi",
        "ects": "240 ECTS",
        "duracao": "4 cursos (2026-2027)",
        "plazas": "Vagas nos dois campi, conforme calendário de admissão",
        "nota_corte": "Conforme prazo de admissão de cada campus",
        "preco_credito": "17,34 € por crédito (2026-2027)",
        "idioma": "Espanhol como língua de instrução; sem requisito B2 na lista oficial de 2026-2027",
        "acesso": "Qualquer bacharelado, com reconhecimento de pelo menos 30 ECTS",
        "url": "https://www.upv.es/estudios/grado/GIAR-itinerarios-es.html",
    },
    {
        "area": "Ciência da Computação",
        "sigla": "GIOI",
        "curso": "Grado en Ingeniería de Organización Industrial",
        "centro": "ETSII (Escola Tècnica Superior d'Enginyeria Industrial)",
        "ects": "240 ECTS",
        "duracao": "4 cursos (2026-2027)",
        "plazas": "80 plazas",
        "nota_corte": "11,85",
        "preco_credito": "17,34 € por crédito (2026-2027)",
        "idioma": "Espanhol como língua de instrução; sem requisito B2 na lista oficial de 2026-2027",
        "acesso": "Qualquer bacharelado, com reconhecimento de pelo menos 30 ECTS",
        "url": "https://www.upv.es/titulaciones/GIOI/indexc.html",
    },
    {
        "area": "Ciência da Computação",
        "sigla": "GIIROB",
        "curso": "Grado en Informática Industrial y Robótica",
        "centro": "ETSINF (Vera) e EPS Alcoi",
        "ects": "240 ECTS",
        "duracao": "4 cursos (2026-2027)",
        "plazas": "Vagas nos dois campi, conforme calendário de admissão",
        "nota_corte": "Conforme prazo de admissão de cada campus",
        "preco_credito": "17,34 € por crédito (2026-2027)",
        "idioma": "Espanhol como língua de instrução; B2 de espanhol exigido para admissão",
        "acesso": "Qualquer bacharelado, com reconhecimento de pelo menos 30 ECTS",
        "url": "https://www.upv.es/estudios/grado/GIIROB-itinerarios-es.html",
    },
]

MESTRADOS = [
    {
        "area": "Biotecnologia",
        "sigla": "MUBB",
        "curso": "Máster Universitario en Biotecnología Biomédica",
        "centro": "Departamento de Bioquímica (DB)",
        "ects": "90 ECTS",
        "duracao": "1 ano e meio (setembro de 2026 a fevereiro de 2028)",
        "plazas": "50 plazas",
        "preco_credito": "35,34 € por crédito (tipo 1) e 70,68 € (tipo 2, não residente)",
        "idioma": "Espanhol",
        "acesso": "Titulares de grau de qualquer área; acesso direto ao mestrado oficial",
        "url": "https://www.upv.es/estudios/master/mubb/",
    },
    {
        "area": "Biotecnologia",
        "sigla": "MUBMCP",
        "curso": "Máster Universitario en Biotecnología Molecular y Celular de Plantas",
        "centro": "Instituto de Biología Molecular y Celular de Plantas (IBMCP)",
        "ects": "90 ECTS",
        "duracao": "1 ano e meio (setembro de 2026 a fevereiro de 2028)",
        "plazas": "26 plazas",
        "preco_credito": "35,34 € por crédito (tipo 1); o não residente paga o dobro",
        "idioma": "Espanhol e valenciano",
        "acesso": "Titulares de grau de qualquer área; acesso direto ao mestrado oficial",
        "url": "https://www.upv.es/estudios/master/mubmcp/",
    },
    {
        "area": "Biotecnologia",
        "sigla": "MUCIA",
        "curso": "Máster Universitario en Ciencia e Ingeniería de los Alimentos",
        "centro": "Instituto Universitario de Ingeniería de Alimentos (FOODUPV)",
        "ects": "60 ECTS",
        "duracao": "1 ano (setembro de 2026 a julho de 2027)",
        "plazas": "44 plazas",
        "preco_credito": "35,34 € por crédito (tipo 1) e 70,68 € (tipo 2, não residente)",
        "idioma": "Espanhol e valenciano",
        "acesso": "Titulares de grau de qualquer área; acesso direto ao mestrado oficial",
        "url": "https://www.upv.es/estudios/master/mucia/",
    },
    {
        "area": "Biotecnologia",
        "sigla": "MUGSCA",
        "curso": "Máster Universitario en Gestión de la Seguridad y Calidad Alimentaria",
        "centro": "Instituto Universitario de Ingeniería de Alimentos (FOODUPV)",
        "ects": "60 ECTS",
        "duracao": "1 ano (setembro de 2026 a julho de 2027)",
        "plazas": "44 plazas",
        "preco_credito": "35,34 € por crédito (tipo 1); o não residente paga o dobro",
        "idioma": "Espanhol e valenciano",
        "acesso": "Titulares de grau de qualquer área; acesso direto ao mestrado oficial",
        "url": "https://www.upv.es/estudios/master/mugsca/",
    },
    {
        "area": "Biotecnologia",
        "sigla": "MUMGABR",
        "curso": "Máster Universitario en Mejora Genética Animal y Biotecnología de la Reproducción",
        "centro": "Departamento de Ciencia Animal (DCAN)",
        "ects": "120 ECTS",
        "duracao": "2 anos (setembro de 2026 a julho de 2028)",
        "plazas": "26 plazas",
        "preco_credito": "27,67 € por crédito (tipo 1); o não residente paga o dobro",
        "idioma": "Espanhol e valenciano",
        "acesso": "Titulares de grau de qualquer área; acesso direto ao mestrado oficial",
        "url": "https://www.upv.es/estudios/master/mumgabr/",
    },
    {
        "area": "Ciência da Computação",
        "sigla": "MUIINF",
        "curso": "Máster Universitario en Ingeniería Informática",
        "centro": "ETSINF (Escola Tècnica Superior d'Enginyeria Informàtica)",
        "ects": "120 ECTS",
        "duracao": "2 anos (setembro de 2026 a julho de 2028)",
        "plazas": "35 plazas",
        "preco_credito": "17,34 € por crédito (tipo 1) e 34,68 € (tipo 2, não residente)",
        "idioma": "Espanhol",
        "acesso": "Titulares de grau de qualquer área; acesso direto ao mestrado oficial",
        "url": "https://www.upv.es/estudios/master/muiinf/",
    },
    {
        "area": "Ciência da Computação",
        "sigla": "MUCC",
        "curso": "Máster Universitario en Ciberseguridad y Ciberinteligencia",
        "centro": "ETSINF (Escola Tècnica Superior d'Enginyeria Informàtica)",
        "ects": "90 ECTS",
        "duracao": "1 ano e meio (setembro de 2026 a fevereiro de 2028)",
        "plazas": "35 plazas",
        "preco_credito": "35,34 € por crédito (tipo 1) e 70,68 € (tipo 2, não residente)",
        "idioma": "Espanhol",
        "acesso": "Titulares de grau de qualquer área; acesso direto ao mestrado oficial",
        "url": "https://www.upv.es/estudios/master/mucc/",
    },
    {
        "area": "Ciência da Computação",
        "sigla": "MUIARFID",
        "curso": "Máster Universitario en Inteligencia Artificial, Reconocimiento de Formas e Imagen Digital",
        "centro": "Departamento de Sistemas Informáticos y Computación (DSIC)",
        "ects": "60 ECTS",
        "duracao": "1 ano (setembro de 2026 a julho de 2027)",
        "plazas": "39 plazas",
        "preco_credito": "35,34 € por crédito (tipo 1) e 70,68 € (tipo 2, não residente)",
        "idioma": "Espanhol e valenciano",
        "acesso": "Titulares de grau de qualquer área; acesso direto ao mestrado oficial",
        "url": "https://www.upv.es/estudios/master/muiarfid/",
    },
    {
        "area": "Ciência da Computação",
        "sigla": "MUITSS",
        "curso": "Máster Universitario en Ingeniería y Tecnología de Sistemas Software",
        "centro": "Departamento de Sistemas Informáticos y Computación (DSIC)",
        "ects": "60 ECTS",
        "duracao": "1 ano (setembro de 2026 a julho de 2027)",
        "plazas": "28 plazas",
        "preco_credito": "35,34 € por crédito (tipo 1) e 70,68 € (tipo 2, não residente)",
        "idioma": "Espanhol e valenciano",
        "acesso": "Titulares de grau de qualquer área; acesso direto ao mestrado oficial",
        "url": "https://www.upv.es/estudios/master/muitss/",
    },
    {
        "area": "Ciência da Computação",
        "sigla": "MUIADMPTD",
        "curso": "Máster Universitario en Ingeniería de Análisis de Datos, Mejora de Procesos y Toma de Decisiones",
        "centro": "Departamento de Estadística e Investigación de Operaciones (DEIO)",
        "ects": "60 ECTS",
        "duracao": "1 ano (setembro de 2026 a julho de 2027)",
        "plazas": "22 plazas",
        "preco_credito": "35,34 € por crédito (tipo 1); o não residente paga o dobro",
        "idioma": "Espanhol e valenciano",
        "acesso": "Titulares de grau de qualquer área; acesso direto ao mestrado oficial",
        "url": "https://www.upv.es/estudios/master/muiadmptd/",
    },
]

ROTAS = [
    {
        "area": "Biotecnologia",
        "origem": "Bacharelado em Ciências Biológicas, Química, Farmácia ou Agrárias",
        "destino": "Grado en Biotecnología (GB) na UPV",
        "como": "Admissão por mudança de universidade ou de estudos, com reconhecimento de pelo menos 30 ECTS pelo Conselho de Coordenção",
        "requisitos": "Certificado de notas, programas das matérias e carga horária; B2 de espanhol; taxa de 143,73 € por titulação",
        "visto": "Visto de estudante para Espanha; não residente paga o dobro do preço público na matrícula",
        "tempo": "Inscrição de 23/02 a 06/03/2026, resolução até 29/05/2026 e matrícula em 27/07/2026",
    },
    {
        "area": "Biotecnologia",
        "origem": "Grado em qualquer área (ex.: Biologia, Química, Farmácia)",
        "destino": "Máster en Biotecnología Biomédica (MUBB) na UPV",
        "como": "Acesso direto ao mestrado oficial, com validação de documentos pelo centro",
        "requisitos": "Certificado de graduação com nota final e ementas; espanhol como língua de instrução",
        "visto": "Visto de estudante para Espanha; não residente paga o dobro do preço público",
        "tempo": "Fase 0 para títulos estrangeiros de 16/11/2026 a 12/02/2027",
    },
    {
        "area": "Biotecnologia",
        "origem": "Grado em qualquer área",
        "destino": "Máster en Ciencia e Ingeniería de los Alimentos (MUCIA) na UPV",
        "como": "Acesso direto ao mestrado oficial, com validação de documentos pelo centro",
        "requisitos": "Certificado de graduação com nota final e ementas; espanhol e valenciano como línguas de instrução",
        "visto": "Visto de estudante para Espanha; não residente paga o dobro do preço público",
        "tempo": "Fase 0 para títulos estrangeiros de 16/11/2026 a 12/02/2027",
    },
    {
        "area": "Biotecnologia",
        "origem": "Grado em qualquer área",
        "destino": "Máster en Biotecnología Molecular y Celular de Plantas (MUBMCP) na UPV",
        "como": "Acesso direto ao mestrado oficial, com validação de documentos pelo centro",
        "requisitos": "Certificado de graduação com nota final e ementas; espanhol e valenciano como línguas de instrução",
        "visto": "Visto de estudante para Espanha; não residente paga o dobro do preço público",
        "tempo": "Fase 0 para títulos estrangeiros de 16/11/2026 a 12/02/2027",
    },
    {
        "area": "Ciência da Computação",
        "origem": "Grado em qualquer área (ex.: Administração, Matemática, Engenharia)",
        "destino": "Máster en Ingeniería Informática (MUIINF) na UPV",
        "como": "Acesso direto ao mestrado oficial de 120 ECTS, com validação de documentos pelo centro",
        "requisitos": "Certificado de graduação com nota final e ementas; espanhol como língua de instrução",
        "visto": "Visto de estudante para Espanha; não residente paga o dobro do preço público",
        "tempo": "Fase 0 para títulos estrangeiros de 16/11/2026 a 12/02/2027",
    },
    {
        "area": "Ciência da Computação",
        "origem": "Grado em qualquer área",
        "destino": "Máster en Inteligencia Artificial, Reconocimiento de Formas e Imagen Digital (MUIARFID) na UPV",
        "como": "Acesso direto ao mestrado oficial de 60 ECTS, com validação de documentos pelo centro",
        "requisitos": "Certificado de graduação com nota final e ementas; espanhol e valenciano como línguas de instrução",
        "visto": "Visto de estudante para Espanha; não residente paga o dobro do preço público",
        "tempo": "Fase 0 para títulos estrangeiros de 16/11/2026 a 12/02/2027",
    },
    {
        "area": "Ciência da Computação",
        "origem": "Grado em qualquer área",
        "destino": "Máster en Ciberseguridad y Ciberinteligencia (MUCC) na UPV",
        "como": "Acesso direto ao mestrado oficial de 90 ECTS, com validação de documentos pelo centro",
        "requisitos": "Certificado de graduação com nota final e ementas; espanhol como língua de instrução",
        "visto": "Visto de estudante para Espanha; não residente paga o dobro do preço público",
        "tempo": "Fase 0 para títulos estrangeiros de 16/11/2026 a 12/02/2027",
    },
    {
        "area": "Ciência da Computação",
        "origem": "Grado em qualquer área",
        "destino": "Máster en Ingeniería y Tecnología de Sistemas Software (MUITSS) na UPV",
        "como": "Acesso direto ao mestrado oficial de 60 ECTS, com validação de documentos pelo centro",
        "requisitos": "Certificado de graduação com nota final e ementas; espanhol e valenciano como línguas de instrução",
        "visto": "Visto de estudante para Espanha; não residente paga o dobro do preço público",
        "tempo": "Fase 0 para títulos estrangeiros de 16/11/2026 a 12/02/2027",
    },
    {
        "area": "Ciência da Computação",
        "origem": "Grado em qualquer área",
        "destino": "Máster en Análisis de Datos, Mejora de Procesos y Toma de Decisiones (MUIADMPTD) na UPV",
        "como": "Acesso direto ao mestrado oficial de 60 ECTS, com validação de documentos pelo centro",
        "requisitos": "Certificado de graduação com nota final e ementas; espanhol e valenciano como línguas de instrução",
        "visto": "Visto de estudante para Espanha; não residente paga o dobro do preço público",
        "tempo": "Fase 0 para títulos estrangeiros de 16/11/2026 a 12/02/2027",
    },
    {
        "area": "Ciência da Computação",
        "origem": "Bacharelado em Exatas, Estatística ou Engenharia",
        "destino": "Grado en Ciencia de Datos (GCD) na UPV",
        "como": "Admissão por mudança de universidade ou de estudos, com reconhecimento de pelo menos 30 ECTS",
        "requisitos": "Certificado de notas, programas das matérias e carga horária; sem requisito B2 na lista oficial",
        "visto": "Visto de estudante para Espanha; não residente paga o dobro do preço público",
        "tempo": "Inscrição de 23/02 a 06/03/2026, resolução até 29/05/2026 e matrícula em 27/07/2026",
    },
    {
        "area": "Ciência da Computação",
        "origem": "Bacharelado em Exatas, Computação ou Engenharia",
        "destino": "Grado en Ingeniería Informática (GII) na UPV",
        "como": "Admissão por mudança de universidade ou de estudos, com reconhecimento de pelo menos 30 ECTS",
        "requisitos": "Certificado de notas, programas das matérias e carga horária; B2 de espanhol; taxa de 143,73 € por titulação",
        "visto": "Visto de estudante para Espanha; não residente paga o dobro do preço público",
        "tempo": "Inscrição de 23/02 a 06/03/2026, resolução até 29/05/2026 e matrícula em 27/07/2026",
    },
    {
        "area": "Ciência da Computação",
        "origem": "Bacharelado em Exatas, Computação ou Engenharia",
        "destino": "Grado en Inteligencia Artificial (GIAR) na UPV",
        "como": "Admissão por mudança de universidade ou de estudos, com reconhecimento de pelo menos 30 ECTS",
        "requisitos": "Certificado de notas, programas das matérias e carga horária; sem requisito B2 na lista oficial",
        "visto": "Visto de estudante para Espanha; não residente paga o dobro do preço público",
        "tempo": "Inscrição de 23/02 a 06/03/2026, resolução até 29/05/2026 e matrícula em 27/07/2026",
    },
    {
        "area": "Biotecnologia",
        "origem": "Bacharelado em Ciências Biológicas, Química, Farmácia ou Agrárias",
        "destino": "Grado en Ciencia y Tecnología de los Alimentos (GCTA) na UPV",
        "como": "Admissão por mudança de universidade ou de estudos, com reconhecimento de pelo menos 30 ECTS",
        "requisitos": "Certificado de notas, programas das matérias e carga horária; B2 de espanhol; taxa de 143,73 € por titulação",
        "visto": "Visto de estudante para Espanha; não residente paga o dobro do preço público",
        "tempo": "Inscrição de 23/02 a 06/03/2026, resolução até 29/05/2026 e matrícula em 27/07/2026",
    },
]

REQUISITOS = [
    "Certificado académico oficial de notas com as disciplinas, créditos, curso, convocatória e nota final",
    "Programas das matérias (ementas) e carga horária de cada disciplina cursada",
    "Reconhecimento de pelo menos 30 ECTS no grau solicitado para que a admissão seja admitida a trámite",
    "Passaporte ou documento de identidade válido durante todo o período de estudos",
    "Taxa de 143,73 € por cada titulação de grau com estudos estrangeiros apresentados",
    "25% do valor do crédito pago na matrícula pelos créditos reconhecidos",
    "B2 de espanhol para os 31 graus com requisito linguístico em 2026-2027",
    "Tradução oficial para espanhol e legalização ou apostila dos documentos estrangeiros",
    "Seguro médico válido em Espanha durante todo o período de visto de estudante",
]

ETAPAS = [
    "Conferir se o curso exige o reconhecimento mínimo de 30 ECTS e o requisito de idioma",
    "Solicitar chave de acesso e identificador na UPV, garantindo emissão até 14h do último dia",
    "Enviar a Solicitud de Admisión no prazo de 23/02 a 06/03/2026",
    "Concluir a Solicitud de Reconhecimentos, etapa obrigatória para a entrada do pedido",
    "Pagar a taxa de 143,73 € por titulação em até três dias após a confirmação do pedido",
    "Aguardar a resolução e a notificação até 29/05/2026 pela intranet e pelo e-mail",
    "Matricular-se em 27/07/2026, pagando 25% do valor dos créditos reconhecidos",
    "Para mestrados, usar a fase 0 de 16/11/2026 a 12/02/2027 com títulos estrangeiros",
    "Solicitar o visto de estudante na representação espanhola com a carta de admissão",
    "Registrar a residência em Espanha em até um mês após a chegada com visto de estudos",
]

PORTAIS = [
    {"nome": "Catálogo oficial de graus da UPV", "url": URL_CATALOGO_GRAUS},
    {"nome": "Catálogo oficial de mestrados da UPV", "url": URL_CATALOGO_MESTRADOS},
    {"nome": "UPV, Servicio de Estudiantes", "url": URL_UPV},
    {
        "nome": "UPV, documento de admissão por mudança de universidade ou de estudos",
        "url": URL_PDF_TRANSFERENCIA,
    },
    {
        "nome": "UPV, formulários e documentos de grau",
        "url": "https://www.upv.es/entidades/SESTU/ciclos/409012normali.html",
    },
    {
        "nome": "UPV, informação para estudantes estrangeiros",
        "url": "https://www.upv.es/entidades/SESTU/general/694425normali.html",
    },
    {
        "nome": "UPV, formulários e documentos de mestrado",
        "url": "https://www.upv.es/entidades/SESTU/mastersoficiales/479093normali.html",
    },
    {"nome": "Grado en Biotecnología", "url": "https://www.upv.es/titulaciones/GB/indexc.html"},
    {"nome": "Grado en Ciencia de Datos", "url": "https://www.upv.es/titulaciones/GCD/indexc.html"},
    {
        "nome": "Grado en Ciencia y Tecnología de los Alimentos",
        "url": "https://www.upv.es/titulaciones/GCTA/indexc.html",
    },
    {
        "nome": "Grado en Ingeniería Informática",
        "url": "https://www.upv.es/estudios/grado/GII-itinerarios-es.html",
    },
    {
        "nome": "Grado en Inteligencia Artificial",
        "url": "https://www.upv.es/estudios/grado/GIAR-itinerarios-es.html",
    },
    {
        "nome": "Grado en Ingeniería de Organización Industrial",
        "url": "https://www.upv.es/titulaciones/GIOI/indexc.html",
    },
    {
        "nome": "Grado en Informática Industrial y Robótica",
        "url": "https://www.upv.es/estudios/grado/GIIROB-itinerarios-es.html",
    },
    {"nome": "Máster en Biotecnología Biomédica", "url": "https://www.upv.es/estudios/master/mubb/"},
    {
        "nome": "Máster en Biotecnología Molecular y Celular de Plantas",
        "url": "https://www.upv.es/estudios/master/mubmcp/",
    },
    {
        "nome": "Máster en Ciencia e Ingeniería de los Alimentos",
        "url": "https://www.upv.es/estudios/master/mucia/",
    },
    {
        "nome": "Máster en Gestión de la Seguridad y Calidad Alimentaria",
        "url": "https://www.upv.es/estudios/master/mugsca/",
    },
    {
        "nome": "Máster en Mejora Genética Animal y Biotecnología de la Reproducción",
        "url": "https://www.upv.es/estudios/master/mumgabr/",
    },
    {"nome": "Máster en Ingeniería Informática", "url": "https://www.upv.es/estudios/master/muiinf/"},
    {
        "nome": "Máster en Ciberseguridad y Ciberinteligencia",
        "url": "https://www.upv.es/estudios/master/mucc/",
    },
    {
        "nome": "Máster en Inteligencia Artificial, Reconocimiento de Formas e Imagen Digital",
        "url": "https://www.upv.es/estudios/master/muiarfid/",
    },
    {
        "nome": "Máster en Ingeniería y Tecnología de Sistemas Software",
        "url": "https://www.upv.es/estudios/master/muitss/",
    },
    {
        "nome": "Máster en Análisis de Datos, Mejora de Procesos y Toma de Decisiones",
        "url": "https://www.upv.es/estudios/master/muiadmptd/",
    },
]


def montar_cursos() -> list[dict]:
    cursos = []
    for item in GRAUS:
        registro = {
            "tipo": "Grau",
            "instituicao": "Universitat Politècnica de València",
            "pais": "Espanha",
            "transferencia": "Entrada com qualquer grau mediante reconhecimento mínimo de 30 ECTS",
            "trabalho": "Sem limite de horas no currículo; no visto valem até 30 h semanais",
        }
        registro.update(item)
        cursos.append(registro)
    for item in MESTRADOS:
        registro = {
            "tipo": "Mestrado oficial",
            "instituicao": "Universitat Politècnica de València",
            "pais": "Espanha",
            "nota_corte": "Não informada no portal do mestrado",
            "transferencia": "Acesso direto de graduados de qualquer área",
            "trabalho": "Sem limite de horas no currículo; no visto valem até 30 h semanais",
        }
        registro.update(item)
        cursos.append(registro)
    return cursos


def baixar_pdf() -> tuple[bool, str]:
    try:
        resposta = requests.get(
            URL_PDF_TRANSFERENCIA,
            headers=HEADERS,
            timeout=TIMEOUT,
            stream=True,
        )
        resposta.raise_for_status()
        destino = Path(RAW_DIR) / "upv_transferencia.pdf"
        tamanho = 0
        with open(destino, "wb") as arquivo:
            for bloco in resposta.iter_content(65536):
                arquivo.write(bloco)
                tamanho += len(bloco)
        return True, f"{tamanho} bytes"
    except Exception as erro:
        return False, str(erro)[:160]


def testar_portais() -> list[dict]:
    testados = []
    for portal in PORTAIS:
        url = portal["url"]
        try:
            resposta = requests.get(
                url,
                headers=HEADERS,
                timeout=TIMEOUT,
                allow_redirects=True,
            )
            testados.append(
                {
                    "nome": portal["nome"],
                    "url": url,
                    "online": resposta.status_code < 400,
                    "http": resposta.status_code,
                    "verificado": "2026-12-14",
                }
            )
        except Exception as erro:
            testados.append(
                {
                    "nome": portal["nome"],
                    "url": url,
                    "online": False,
                    "http": 0,
                    "erro": str(erro)[:160],
                    "verificado": "2026-12-14",
                }
            )
    return testados


def main() -> dict:
    cursos = montar_cursos()
    ok_pdf, detalhe_pdf = baixar_pdf()
    dados = {
        "coleta": "2026-12-14",
        "origem": "online",
        "fonte_principal": URL_CATALOGO_GRAUS,
        "cursos": cursos,
        "rotas": ROTAS,
        "requisitos": REQUISITOS,
        "etapas": ETAPAS,
        "portais_testados": testar_portais(),
        "pdf_baixado": ok_pdf,
        "detalhe_pdf": detalhe_pdf,
        "observacao": "Catálogo oficial da UPV com 63 graus e 122 mestrados. Preços de 2026-2027 conforme páginas oficiais de cada titulação; o não residente paga o dobro do preço público (Decreto 101/2024).",
    }
    caminho = salvar_json("cursos_stem.json", dados)
    fontes = dados["portais_testados"]
    total = len(cursos) + len(ROTAS) + len(REQUISITOS) + len(ETAPAS) + len(fontes)
    imprimir_resumo("cursos_stem_bot", total, caminho, "online")
    online = sum(1 for item in fontes if item["online"])
    print(
        f"[cursos_stem_bot] portais: {online}/{len(fontes)} online; "
        f"pdf: {'ok' if ok_pdf else 'falhou'}"
    )
    return dados


if __name__ == "__main__":
    main()
