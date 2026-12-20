"""Classifica eventos de autenticação sintéticos sem rede ou acesso a serviços."""
import argparse
import csv
from collections import Counter, defaultdict


def analisar(eventos, limite_concentrado=5, limite_distribuido=4):
    grupos = defaultdict(Counter)
    for evento in eventos:
        chave = (evento["origem"], evento["servico"])
        contas = grupos[chave]
        if evento["resultado"] == "FALHA":
            contas[evento["conta"]] += 1
    resultados = []
    for (origem, servico), contas in sorted(grupos.items()):
        alertas = []
        if contas and max(contas.values()) >= limite_concentrado:
            alertas.append("Falhas concentradas")
        if len(contas) >= limite_distribuido:
            alertas.append("Falhas distribuidas")
        resultados.append({
            "origem": origem,
            "servico": servico,
            "falhas": sum(contas.values()),
            "contas": len(contas),
            "classificacao": " + ".join(alertas) or "Sem alerta",
        })
    return resultados


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("arquivo", help="CSV de eventos sinteticos")
    args = parser.parse_args()
    with open(args.arquivo, encoding="utf-8", newline="") as arquivo:
        eventos = list(csv.DictReader(arquivo))
    for linha in analisar(eventos):
        print("{origem} | {servico} | falhas={falhas} | contas={contas} | {classificacao}".format(**linha))


if __name__ == "__main__":
    main()
