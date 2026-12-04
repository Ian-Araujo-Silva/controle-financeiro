# 💰 Controle Financeiro
[![Testes](https://github.com/Ian-Araujo-Silva/controle-financeiro/actions/workflows/testes.yml/badge.svg)](https://github.com/Ian-Araujo-Silva/controle-financeiro/actions/workflows/testes.yml)

Controle de gastos pessoal pela linha de comando, em Python, sem nenhuma dependência externa.

## Funcionalidades

- Registrar **entradas** e **saídas** com categoria e data
- **Extrato** com saldo, geral ou filtrado por mês
- **Resumo** de gastos por categoria, com gráfico de barras no terminal
- Dados salvos em `financas.json`
- Testes automáticos com `unittest`

## Como usar

Requer Python 3.10+.

```text
$ python -m financas entrada 2000 "Salário" -c trabalho
Registrado: Salário R$ 2.000,00 [trabalho]
$ python -m financas saida 800 "Aluguel" -c casa
$ python -m financas saida 350.50 "Mercado" -c comida
$ python -m financas saida 25 "Lanche" -c comida

$ python -m financas resumo
casa              R$ 800,00  ████████████████████
comida            R$ 375,50  █████████

Total gasto: R$ 1.175,50

$ python -m financas extrato -m 2026-12
```

Para remover uma transação, use o número que aparece no extrato: `python -m financas remover 3`.

## Testes

```bash
python -m unittest discover tests
```

## Estrutura

```
financas/
  modelo.py     regras: Transacao, Carteira, saldo e resumo
  __main__.py   interface de linha de comando (argparse)
tests/
  test_modelo.py
```
