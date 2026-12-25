"""
Gerador de Questões de Informática
-----------------------------------
Banco de questões em JSON, simulado no terminal com correção
automática e relatório de acertos por tema.

Autor: Carlos Sérgio
Tecnologias: Python (json, random, modularização, exceções)
"""

import json
import random
from collections import defaultdict


def carregar_questoes(caminho: str = "questoes.json") -> list:
    """Carrega o banco de questões validando a estrutura mínima."""
    try:
        with open(caminho, encoding="utf-8") as arquivo:
            questoes = json.load(arquivo)
    except FileNotFoundError:
        raise SystemExit(f"Banco de questões não encontrado: {caminho}")
    except json.JSONDecodeError as erro:
        raise SystemExit(f"JSON inválido em {caminho}: {erro}")

    for i, q in enumerate(questoes, start=1):
        for campo in ("tema", "pergunta", "alternativas", "correta"):
            if campo not in q:
                raise SystemExit(f"Questão {i} sem o campo '{campo}'.")
    return questoes


def aplicar_simulado(questoes: list, quantidade: int = 5) -> dict:
    """Sorteia questões, coleta respostas e devolve o desempenho por tema."""
    selecionadas = random.sample(questoes, min(quantidade, len(questoes)))
    desempenho = defaultdict(lambda: {"acertos": 0, "total": 0})

    for numero, questao in enumerate(selecionadas, start=1):
        print(f"\nQuestão {numero} [{questao['tema']}]")
        print(questao["pergunta"])
        for letra, texto in questao["alternativas"].items():
            print(f"  {letra}) {texto}")

        while True:
            resposta = input("Sua resposta: ").strip().upper()
            if resposta in questao["alternativas"]:
                break
            print("Digite uma das letras das alternativas.")

        desempenho[questao["tema"]]["total"] += 1
        if resposta == questao["correta"]:
            print("Correto!")
            desempenho[questao["tema"]]["acertos"] += 1
        else:
            print(f"Incorreto. Resposta certa: {questao['correta']}")
            if questao.get("comentario"):
                print(questao["comentario"])

    return desempenho


def mostrar_relatorio(desempenho: dict) -> None:
    total = sum(d["total"] for d in desempenho.values())
    acertos = sum(d["acertos"] for d in desempenho.values())
    print("\n" + "=" * 50)
    print(f"RESULTADO: {acertos}/{total} acertos ({acertos / total:.0%})")
    print("Desempenho por tema:")
    for tema, dados in sorted(desempenho.items()):
        print(f"  {tema}: {dados['acertos']}/{dados['total']}")
    fracos = [t for t, d in desempenho.items() if d["acertos"] < d["total"]]
    if fracos:
        print("Temas para revisar:", ", ".join(fracos))
    else:
        print("Parabéns, gabaritou!")


if __name__ == "__main__":
    banco = carregar_questoes()
    print(f"Banco carregado: {len(banco)} questões.")
    resultado = aplicar_simulado(banco, quantidade=5)
    mostrar_relatorio(resultado)
