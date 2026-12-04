"""Interface de linha de comando:  python -m financas <comando> ..."""

import argparse
import sys

from .modelo import Carteira

ARQUIVO = "financas.json"


def moeda(valor: float) -> str:
    texto = f"{abs(valor):,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"{'-' if valor < 0 else ''}R$ {texto}"


def barra(valor: float, maximo: float, largura: int = 20) -> str:
    return "█" * max(1, round(valor / maximo * largura)) if maximo else ""


def main(argv=None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")  # acentos e "█" no terminal do Windows
    p = argparse.ArgumentParser(prog="financas", description="Controle financeiro pessoal")
    sub = p.add_subparsers(dest="comando", required=True)

    for nome, ajuda in (("entrada", "registra um dinheiro que entrou"), ("saida", "registra um gasto")):
        s = sub.add_parser(nome, help=ajuda)
        s.add_argument("valor", type=float)
        s.add_argument("descricao")
        s.add_argument("-c", "--categoria", default="geral")
        s.add_argument("-d", "--data", help="AAAA-MM-DD (padrão: hoje)")

    s = sub.add_parser("extrato", help="lista as transações")
    s.add_argument("-m", "--mes", help="AAAA-MM")
    s = sub.add_parser("resumo", help="gastos por categoria")
    s.add_argument("-m", "--mes", help="AAAA-MM")
    s = sub.add_parser("remover", help="remove a transação pelo número do extrato")
    s.add_argument("numero", type=int)

    args = p.parse_args(argv)
    carteira = Carteira(ARQUIVO)

    try:
        if args.comando in ("entrada", "saida"):
            sinal = 1 if args.comando == "entrada" else -1
            t = carteira.adicionar(args.descricao, sinal * abs(args.valor), args.categoria, args.data)
            carteira.salvar()
            print(f"Registrado: {t.descricao} {moeda(t.valor)} [{t.categoria}]")

        elif args.comando == "extrato":
            itens = [(i, t) for i, t in enumerate(carteira.transacoes) if not args.mes or t.mes == args.mes]
            if not itens:
                print("Nenhuma transação.")
            for i, t in itens:
                print(f"#{i + 1:<3} {t.data}  {t.descricao:<25} {t.categoria:<12} {moeda(t.valor):>14}")
            print(f"\nSaldo: {moeda(carteira.saldo(args.mes))}")

        elif args.comando == "resumo":
            gastos = carteira.resumo_gastos(args.mes)
            if not gastos:
                print("Nenhum gasto registrado.")
            maior = max(gastos.values(), default=0)
            for cat, total in gastos.items():
                print(f"{cat:<12} {moeda(total):>14}  {barra(total, maior)}")
            print(f"\nTotal gasto: {moeda(sum(gastos.values()))}")

        elif args.comando == "remover":
            t = carteira.remover(args.numero - 1)
            carteira.salvar()
            print(f"Removido: {t.descricao}")

    except (ValueError, IndexError) as erro:
        print(f"Erro: {erro}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
