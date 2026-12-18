import json

from utils import salvar_json, imprimir_resumo

CRITERIO = (
    "Dados para quem tem pouco ou nenhum dinheiro: comprovação de meios do visto, custos fixos de estudante, "
    "moradia e alimentação baratas, rotas de entrada que não exigem dinheiro e podem remunerar, economia no dia a dia "
    "e plano de contingência. Valores e regras extraídos de páginas oficiais com endereço verificado nesta edição."
)

VERIFICACAO_MEIOS = [
    {
        "pais": "DE",
        "regra": "comprovante de meios de 992 euros por mês, ou 11.904 euros por ano, desde 1 de outubro de 2024",
        "detalhe": "exigido no pedido de visto de estudante ou, no mais tardar, no pedido de autorização de residência",
        "fonte": "Universidade de Bonn, página de custos e financiamento para estudantes internacionais",
        "url": "https://www.uni-bonn.de/de/studium/internationale-studierende/kosten-und-finanzierung-fuer-internationale-studierende",
    }
]

MEIOS_ALTERNATIVOS = [
    {
        "opcao": "Conta bloqueada (Sperrkonto)",
        "como_funciona": "depósito do valor anual em conta bloqueada, com liberação mensal para o estudante",
        "custo_proprio": "exige o valor completo adiantado, mais eventuais taxas de abertura e manutenção",
        "fonte": "Universidade de Bonn (lista de formas de comprovação aceitas)",
        "url": "https://www.uni-bonn.de/de/studium/internationale-studierende/kosten-und-finanzierung-fuer-internationale-studierende",
    },
    {
        "opcao": "Comprovantes de renda e patrimônio dos pais ou responsáveis",
        "como_funciona": "documentos que demonstrem recursos da família, aceitos como forma de comprovação",
        "custo_proprio": "nenhum além da documentação",
        "fonte": "Universidade de Bonn",
        "url": "https://www.uni-bonn.de/de/studium/internationale-studierende/kosten-und-finanzierung-fuer-internationale-studierende",
    },
    {
        "opcao": "Carta de concessão de bolsa de concedente reconhecido",
        "como_funciona": "apresentação da carta da bolsa como comprovação de meios",
        "custo_proprio": "nenhum",
        "fonte": "Universidade de Bonn",
        "url": "https://www.uni-bonn.de/de/studium/internationale-studierende/kosten-und-finanzierung-fuer-internationale-studierende",
    },
    {
        "opcao": "Garantia bancária ou compromisso de custeio",
        "como_funciona": "Bankbürgschaft ou Kostenübernahmeverpflichtung, assinadas por terceiro que assume as despesas",
        "custo_proprio": "eventual taxa bancária, muito inferior ao depósito integral",
        "fonte": "Universidade de Bonn",
        "url": "https://www.uni-bonn.de/de/studium/internationale-studierende/kosten-und-finanzierung-fuer-internationale-studierende",
    },
]

CUSTOS_FIXOS = [
    {
        "pais": "DE",
        "item": "Contribuição semestral dos estudantes na Universidade de Bonn",
        "valor": "363,07 euros no semestre de inverno 2026/2027 e 345,07 euros no semestre de verão de 2026",
        "observacao": "inclui o bilhete semestral de transporte da Alemanha, cota do Studierendenwerk e verba de autoGestão estudantil",
        "fonte": "Universidade de Bonn, página de custos",
        "url": "https://www.uni-bonn.de/de/studium/bewerbung-zulassung-und-einschreibung/kosten",
    },
    {
        "pais": "DE",
        "item": "Contribuição semestral na CAU Kiel",
        "valor": "403,00 euros no semestre de verão de 2027, paga ao Studentenwerk, com valor reajustado a cada semestre",
        "observacao": "inclui bilhete semestral e serviços do Studentenwerk",
        "fonte": "CAU Kiel, página de reinscrição e contribuição semestral",
        "url": "https://www.studium.uni-kiel.de/de/studium-organisieren/studienangelegenheiten/rueckmeldung",
    },
    {
        "pais": "IT",
        "item": "Taxa universitária na Universidade de Bolonha",
        "valor": "quota fixa de 157,04 euros mais taxa regional de 140 euros e parte variável conforme o curso e a renda (ISEE)",
        "observacao": "isenções e bolsas por renda reduzem ou zeram a parte variável",
        "fonte": "Universidade de Bolonha, página de taxas e isenções",
        "url": "https://www.unibo.it/it/studiare/iscrizioni-tasse-e-altre-procedure/lauree-e-lauree-magistrali/tasse-e-contributi",
    },
    {
        "pais": "FR",
        "item": "Direitos de inscrição na Université Paris-Saclay",
        "valor": "178 euros (licence), 255 euros (master) e 398 euros (doutorado) em 2026/2027, conforme decreto ministerial",
        "observacao": "estudantes não-UE não isentos pagam direitos diferenciados de 2.902 euros por ano em licence",
        "fonte": "Université Paris-Saclay, tabela de direitos de inscrição",
        "url": "https://www.universite-paris-saclay.fr/admission/droits-dinscription-de-luniversite-paris-saclay",
    },
]

CUSTO_VIDA = [
    {
        "pais": "DE",
        "cidade": "Bona",
        "valor": "cerca de 1.000 euros por mês de custo de vida para estudantes, com a moradia como maior parcela",
        "fonte": "Universidade de Bonn, custos durante os estudos",
        "url": "https://www.uni-bonn.de/de/studium/internationale-studierende/kosten-und-finanzierung-fuer-internationale-studierende",
    }
]

MORADIA_ALIMENTACAO = [
    {
        "pais": "IT",
        "opcao": "Alojamento universitário, restaurantes universitários e transporte com desconto",
        "detalhe": "a Universidade de Bolonha reúne em uma página as reduções para alojamento, refeições e transporte público nos campi, além de conexão sem fio gratuita nas estruturas universitárias",
        "url": "https://www.unibo.it/it/studiare/vivere-luniversita-e-la-citta",
    },
    {
        "pais": "IT",
        "opcao": "Bolsas e isenções por renda",
        "detalhe": "página propia de bolsas de estudo e benefícios, com cálculos por faixa de renda (ISEE paralelo)",
        "url": "https://www.unibo.it/it/studiare/borse-di-studio-e-agevolazioni",
    },
    {
        "pais": "DE",
        "opcao": "Bilhete semestral incluído na contribuição",
        "detalhe": "o Deutschlandsemesterticket faz parte da contribuição semestral em Bonn (226,80 euros do valor informado) e do valor em Kiel, o que elimina o gasto separado com transporte regional",
        "url": "https://www.uni-bonn.de/de/studium/bewerbung-zulassung-und-einschreibung/kosten",
    },
]

ROTAS_SEM_DINHEIRO = [
    {
        "rota": "Ausbildung (formação profissionalizante dual na Alemanha)",
        "como_funciona": "formação em empresa e escola profissional, com remuneração durante todo o período; a Agência Federal do Emprego descreve a rota como forma de ganhar o próprio dinheiro desde cedo",
        "exigencia": "em geral idade escolar concluída e domínio de alemão, sem necessidade de diploma universitário",
        "remuneracao": "sim, remuneração mensal paga pela empresa formadora",
        "fonte": "Bundesagentur für Arbeit, página de Ausbildung",
        "url": "https://www.arbeitsagentur.de/bildung/ausbildung",
        "vagas": "https://www.ausbildung.de/",
    },
    {
        "rota": "Au pair",
        "como_funciona": "intercâmbio cultural em que a família anfitriã oferece casa, alimentação e mesada em troca de cuidado infantil e apoio leve",
        "exigencia": "idade mínima e interesse em trabalhar com crianças, conforme o país e a família",
        "remuneracao": "mesada pagamento pela família anfitriã, com moradia e alimentação incluídas",
        "fonte": "AuPairWorld, plataforma de candidatos e famílias anfitriãs",
        "url": "https://www.aupairworld.com/en/",
        "vagas": "https://www.aupairworld.com/en/",
    },
    {
        "rota": "Corpo Europeu de Solidariedade (voluntariado)",
        "como_funciona": "atividades de voluntariado na Europa para jovens, com cobertura das despesas básicas pelo programa",
        "exigencia": "entre 18 e 30 anos, conforme a página oficial",
        "remuneracao": "não é salário; o programa cobre despesas como alojamento e alimentação",
        "fonte": "Portal da Juventude da União Europeia, Corpo Europeu de Solidariedade",
        "url": "https://youth.europa.eu/solidarity_en",
        "vagas": "https://youth.europa.eu/solidarity_en",
    },
    {
        "rota": "Trabalho sazonal e temporadas por meio do EURES",
        "como_funciona": "portal oficial da União Europeia para busca de emprego, incluindo trabalhos sazonais e temporários em outros países membros",
        "exigencia": "conforme a vaga, muitos cargos de colheita, hotelaria e serviços aceitam candidatos sem diploma superior",
        "remuneracao": "conforme a vaga e o país",
        "fonte": "EURES, portal de empregos da União Europeia",
        "url": "https://europa.eu/eures",
        "vagas": "https://europa.eu/eures",
    },
    {
        "rota": "Microtarefas e freelance remoto (renda antes de viajar)",
        "como_funciona": "plataformas de microtarefas, tradução e classificação que pagam em euro, libra ou dólar e podem ser feitas do Brasil enquanto a documentação é preparada",
        "exigencia": "cadastro e aprovação por plataforma, sem diploma",
        "remuneracao": "conforme a plataforma e o volume produzido",
        "fonte": "capítulo 21 deste relatório",
        "url": "https://www.prolific.com/participants",
        "vagas": "https://www.clickworker.com/clickworker/",
    },
]

ECONOMIA_DIA_A_DIA = [
    "Restaurante universitário e mercados locais custam uma fração do valor de comer fora todos os dias; a Universidade de Bolonha publica as reduções de alojamento, alimentação e transporte em página própria.",
    "Bilhete semestral de transporte já vem dentro da contribuição semestral nas universidades alemãs mapeadas, o que cobre deslocamentos regionais sem gasto extra.",
    "Wi-Fi gratuito nas estruturas universitárias da Universidade de Bolonha evita plano de dados separado no começo.",
    "Conexão sem fio e software com desconto para estudantes aparecem entre as agevolações publicadas pelas universidades.",
    "Carta de estudante internacional (ISIC) dá descontos em transporte, cultura e alojamento em vários países europeus.",
    "Plano de dados, conta bancária e moradia provisória devem ser resolvidos depois da chegada, comparando preços antes de fechar contrato.",
]

CONTINGENCIA = [
    "Mantenha uma reserva de emergência equivalente a um mês de custo de vida antes de viajar, mesmo que a rota inclua trabalho.",
    "Se o dinheiro acabar, procure o serviço de assistência estudantil da universidade ( Studierendenwerk na Alemanha) e o setor internacional, que orientam sobre bolsas de emergência e apoio alimentar.",
    "Nunca aceite trabalho sem contrato ou pagamento abaixo do piso legal: isso expõe a deportação e a exploração.",
    "Aviso consular e registro na comunidade brasileira do país devem ser feitos na chegada, para ter apoio em caso de emergência.",
    "Trabalho paralelo durante os estudos tem limite legal por país: confirme a regra do capítulo 11 antes de aceitar jornada extra.",
    "Microtarefas e freelance do capítulo 21 são a rede de segurança enquanto a renda local não está garantida.",
]


def executar() -> dict:
    dados = {
        "ano_referencia": 2026,
        "criterio_inclusao": CRITERIO,
        "verificacao_meios": VERIFICACAO_MEIOS,
        "meios_alternativos": MEIOS_ALTERNATIVOS,
        "custos_fixos": CUSTOS_FIXOS,
        "custo_vida": CUSTO_VIDA,
        "moradia_alimentacao": MORADIA_ALIMENTACAO,
        "rotas_sem_dinheiro": ROTAS_SEM_DINHEIRO,
        "economia_dia_a_dia": ECONOMIA_DIA_A_DIA,
        "contingencia": CONTINGENCIA,
    }
    caminho = salvar_json("baixo_orcamento.json", dados)
    imprimir_resumo(
        "baixo_orcamento_bot",
        len(ROTAS_SEM_DINHEIRO) + len(CUSTOS_FIXOS) + len(MEIOS_ALTERNATIVOS),
        caminho,
        "verificacao de meios, custos fixos, moradia e rotas sem dinheiro",
    )
    return dados


if __name__ == "__main__":
    executar()