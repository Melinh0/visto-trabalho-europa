import time

import eurostat_bot
import formacao_bot
import fontes_online_bot
import golpes_bot
import impostos_bot
import perfis_bot
import plataformas_bot
import portais_html_bot
import salarios_bot
import vagas_bot
import vistos_bot
from gerar_relatorio import gerar


def executar() -> None:
    print("=" * 68)
    print("PIPELINE DE COLETA E GERACAO DE RELATORIO")
    print("=" * 68)

    print("\n[1/10] Coletando dados oficiais do Eurostat (API)...")
    try:
        eurostat_bot.coletar_tudo()
    except Exception as e:
        print(f"   [aviso] falha na coleta Eurostat: {e}")

    time.sleep(1)

    print("\n[2/10] Coletando vagas reais em APIs publicas de emprego...")
    fontes_online_bot.coletar_vagas_online()

    print("\n[3/10] Coletando vagas reais em portais HTML (DE, BE, PT, ES)...")
    try:
        portais_html_bot.coletar_portais_html()
    except Exception as e:
        print(f"   [aviso] falha no scraping HTML: {e}")

    print("\n[4/10] Coletando base curada de vagas...")
    vagas_bot.coletar_todos()

    print("\n[5/10] Coletando rotas de visto...")
    vistos_bot.coletar_vistos()

    print("\n[6/10] Coletando salarios de referencia e faixas setoriais...")
    salarios_bot.coletar_salarios()
    salarios_bot.coletar_faixas()

    print("\n[7/10] Coletando tributacao comparada...")
    impostos_bot.coletar_impostos()

    print("\n[8/10] Coletando plataformas e palavras-chave...")
    plataformas_bot.coletar_plataformas()
    plataformas_bot.coletar_palavras_chave()

    print("\n[9/10] Coletando perfis, empresas, formacoes e seguranca...")
    perfis_bot.coletar_perfis()
    perfis_bot.coletar_empresas()
    perfis_bot.calcular_adequacao_por_pais()
    formacao_bot.coletar_formacoes()
    golpes_bot.coletar_red_flags()
    golpes_bot.coletar_verificacoes()

    time.sleep(1)

    print("\n[10/10] Gerando relatorio (Markdown + DOCX)...")
    resultado = gerar()

    print("\n" + "=" * 68)
    print("CONCLUIDO")
    print(f"  Markdown: {resultado['md']}")
    print(f"  DOCX:     {resultado['docx']}")
    print("=" * 68)


if __name__ == "__main__":
    executar()