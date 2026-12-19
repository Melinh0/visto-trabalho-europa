import time

import academico_bot
import baixo_orcamento_bot
import bolsas_pos_bot
import carga_horaria_bot
import cursos_gratuitos_bot
import cursos_stem_bot
import detalhes_vagas_bot
import eurostat_bot
import formacao_bot
import fontes_online_bot
import golpes_bot
import impostos_bot
import ingresso_graduados_bot
import novidades_2026_bot
import perfis_bot
import plataformas_bot
import portais_html_bot
import processo_visto_bot
import salarios_bot
import trabalho_remoto_bot
import transferencia_bot
import traduzir_bot
import universidades_publicas_bot
import upv_bot
import vagas_bot
import verificar_links_bot
import vistos_bot
from gerar_relatorio import gerar_com_paginacao


def executar() -> None:
    print("=" * 68)
    print("PIPELINE DE COLETA E GERACAO DE RELATORIO")
    print("=" * 68)

    print("\n[1/26] Coletando dados oficiais do Eurostat (API)...")
    try:
        eurostat_bot.coletar_tudo()
    except Exception as e:
        print(f"   [aviso] falha na coleta Eurostat: {e}")

    time.sleep(1)

    print("\n[2/26] Coletando vagas reais em APIs publicas de emprego...")
    fontes_online_bot.coletar_vagas_online()

    print("\n[3/26] Coletando vagas reais em portais HTML (DE, BE, PT, ES)...")
    try:
        portais_html_bot.coletar_portais_html()
    except Exception as e:
        print(f"   [aviso] falha no scraping HTML: {e}")

    print("\n[4/26] Coletando base de referência de vagas...")
    vagas_bot.coletar_todos()

    print("\n[5/26] Coletando rotas de visto...")
    vistos_bot.coletar_vistos()

    print("\n[6/26] Coletando processo passo a passo do visto (fontes oficiais)...")
    try:
        processo_visto_bot.coletar_processo_visto()
    except Exception as e:
        print(f"   [aviso] falha no processo_visto_bot: {e}")

    print("\n[7/26] Coletando novidades e dados de 2026...")
    try:
        novidades_2026_bot.coletar_novidades_2026()
    except Exception as e:
        print(f"   [aviso] falha no novidades_2026_bot: {e}")

    print("\n[8/26] Coletando salarios de referencia e faixas setoriais...")
    salarios_bot.coletar_salarios()
    salarios_bot.coletar_faixas()

    print("\n[9/26] Coletando tributacao comparada...")
    impostos_bot.coletar_impostos()

    print("\n[10/26] Coletando plataformas e palavras-chave...")
    plataformas_bot.coletar_plataformas()
    plataformas_bot.coletar_palavras_chave()

    print("\n[11/26] Coletando perfis, empresas, formacoes e seguranca...")
    perfis_bot.coletar_perfis()
    perfis_bot.coletar_empresas()
    perfis_bot.calcular_adequacao_por_pais()
    formacao_bot.coletar_formacoes()
    golpes_bot.coletar_red_flags()
    golpes_bot.coletar_verificacoes()

    print("\n[12/26] Coletando rota academica (universidades, bolsas, trabalho de estudante)...")
    try:
        academico_bot.coletar_academico()
    except Exception as e:
        print(f"   [aviso] falha no academico_bot: {e}")

    print("\n[13/26] Coletando bolsas de pos-graduacao em toda a Europa (com modalidades)...")
    try:
        bolsas_pos_bot.coletar_bolsas_pos()
    except Exception as e:
        print(f"   [aviso] falha no bolsas_pos_bot: {e}")

    time.sleep(1)

    print("\n[14/26] Coletando admissao e transferencia de curso na UPV (fontes oficiais)...")
    try:
        upv_bot.coletar_upv()
    except Exception as e:
        print(f"   [aviso] falha no upv_bot: {e}")

    print("\n[15/26] Coletando procedimentos de transferencia de curso por pais...")
    try:
        transferencia_bot.coletar_transferencia()
    except Exception as e:
        print(f"   [aviso] falha no transferencia_bot: {e}")

    print("\n[16/26] Coletando rotas de ingresso de graduados e visto de estudante...")
    try:
        ingresso_graduados_bot.coletar_ingresso_graduados()
    except Exception as e:
        print(f"   [aviso] falha no ingresso_graduados_bot: {e}")

    print("\n[17/26] Coletando carga horaria, trabalho de estudante e salarios...")
    try:
        carga_horaria_bot.coletar_carga_horaria()
    except Exception as e:
        print(f"   [aviso] falha no carga_horaria_bot: {e}")

    print("\n[18/26] Coletando cursos de Computacao e Biotecnologia na UPV...")
    try:
        cursos_stem_bot.main()
    except Exception as e:
        print(f"   [aviso] falha no cursos_stem_bot: {e}")

    print("\n[19/26] Coletando cursos gratuitos e de baixo custo para os dois perfis...")
    try:
        cursos_gratuitos_bot.executar()
    except Exception as e:
        print(f"   [aviso] falha no cursos_gratuitos_bot: {e}")

    print("\n[20/26] Coletando universidades publicas e calendario de editais...")
    try:
        universidades_publicas_bot.coletar_universidades_publicas()
    except Exception as e:
        print(f"   [aviso] falha no universidades_publicas_bot: {e}")

    print("\n[21/26] Mapeando plataformas de trabalho remoto e freelance (microtarefas, textos, TI e ciencias)...")
    try:
        trabalho_remoto_bot.executar()
    except Exception as e:
        print(f"   [aviso] falha no trabalho_remoto_bot: {e}")

    print("\n[22/26] Levantando custos, comprovacao de meios e rotas de baixo orcamento...")
    try:
        baixo_orcamento_bot.executar()
    except Exception as e:
        print(f"   [aviso] falha no baixo_orcamento_bot: {e}")

    print("\n[23/26] Lendo anuncios das vagas e classificando exigencia de formacao...")
    try:
        detalhes_vagas_bot.executar()
    except Exception as e:
        print(f"   [aviso] falha no detalhes_vagas_bot: {e}")

    print("\n[24/26] Traduzindo nomes de cursos, programas e cargos para portugues...")
    try:
        traduzir_bot.executar()
    except Exception as e:
        print(f"   [aviso] falha no traduzir_bot: {e}")

    time.sleep(1)

    print("\n[25/26] Verificando todos os links do relatorio (apenas HTTP 200 permanece)...")
    try:
        verificar_links_bot.coletar_verificacao()
    except Exception as e:
        print(f"   [aviso] falha no verificar_links_bot: {e}")

    print("\n[26/26] Gerando relatorio (Markdown + DOCX)...")
    resultado = gerar_com_paginacao()

    print("\n" + "=" * 68)
    print("CONCLUIDO")
    print(f"  Markdown: {resultado['md']}")
    print(f"  DOCX:     {resultado['docx']}")
    print("=" * 68)


if __name__ == "__main__":
    executar()