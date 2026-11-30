import time

from config import RAW_DIR

import golpes_bot
import impostos_bot
import perfis_bot
import plataformas_bot
import salarios_bot
import vagas_bot
import vistos_bot
from gerar_relatorio import gerar


def executar() -> None:
    print("=" * 62)
    print("PIPELINE DE COLETA E GERACAO DE RELATORIO")
    print("=" * 62)

    print("\n[1/7] Coletando vagas de emprego...")
    vagas_bot.coletar_todos()

    print("\n[2/7] Coletando rotas de visto...")
    vistos_bot.coletar_vistos()

    print("\n[3/7] Coletando salarios e faixas setoriais...")
    salarios_bot.coletar_salarios()
    salarios_bot.coletar_faixas()

    print("\n[4/7] Coletando tributacao comparada...")
    impostos_bot.coletar_impostos()

    print("\n[5/7] Coletando plataformas e palavras-chave...")
    plataformas_bot.coletar_plataformas()
    plataformas_bot.coletar_palavras_chave()

    print("\n[6/7] Coletando perfis, empresas e seguranca...")
    perfis_bot.coletar_perfis()
    perfis_bot.coletar_empresas()
    perfis_bot.calcular_adequacao_por_pais()
    golpes_bot.coletar_red_flags()
    golpes_bot.coletar_verificacoes()

    time.sleep(1)

    print("\n[7/7] Gerando relatorio (Markdown + DOCX)...")
    resultado = gerar()

    print("\n" + "=" * 62)
    print("CONCLUIDO")
    print(f"  Markdown: {resultado['md']}")
    print(f"  DOCX:     {resultado['docx']}")
    print("=" * 62)


if __name__ == "__main__":
    executar()