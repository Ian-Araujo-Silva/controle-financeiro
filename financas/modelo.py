"""Regras de negócio: transações, saldo e resumo por categoria."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from datetime import date
from pathlib import Path


@dataclass
class Transacao:
    descricao: str
    valor: float  # positivo = entrada, negativo = saída
    categoria: str = "geral"
    data: str = field(default_factory=lambda: date.today().isoformat())

    @property
    def mes(self) -> str:
        return self.data[:7]  # "AAAA-MM"


class Carteira:
    def __init__(self, arquivo: Path | str | None = None):
        self.arquivo = Path(arquivo) if arquivo else None
        self.transacoes: list[Transacao] = []
        if self.arquivo and self.arquivo.exists():
            dados = json.loads(self.arquivo.read_text(encoding="utf-8"))
            self.transacoes = [Transacao(**t) for t in dados]

    def salvar(self) -> None:
        if not self.arquivo:
            return
        dados = [asdict(t) for t in self.transacoes]
        self.arquivo.write_text(json.dumps(dados, ensure_ascii=False, indent=2), encoding="utf-8")

    def adicionar(self, descricao: str, valor: float, categoria: str = "geral", data: str | None = None) -> Transacao:
        if not descricao.strip():
            raise ValueError("A descrição não pode ser vazia.")
        if valor == 0:
            raise ValueError("O valor não pode ser zero.")
        if data:
            date.fromisoformat(data)  # valida o formato AAAA-MM-DD
        t = Transacao(descricao.strip(), round(valor, 2), categoria.strip().lower() or "geral",
                      data or date.today().isoformat())
        self.transacoes.append(t)
        return t

    def remover(self, indice: int) -> Transacao:
        if not 0 <= indice < len(self.transacoes):
            raise IndexError(f"Não existe transação #{indice + 1}.")
        return self.transacoes.pop(indice)

    def filtrar(self, mes: str | None = None) -> list[Transacao]:
        return [t for t in self.transacoes if mes is None or t.mes == mes]

    def saldo(self, mes: str | None = None) -> float:
        return round(sum(t.valor for t in self.filtrar(mes)), 2)

    def resumo_gastos(self, mes: str | None = None) -> dict[str, float]:
        """Total gasto por categoria (valores positivos), do maior para o menor."""
        totais: dict[str, float] = {}
        for t in self.filtrar(mes):
            if t.valor < 0:
                totais[t.categoria] = round(totais.get(t.categoria, 0) - t.valor, 2)
        return dict(sorted(totais.items(), key=lambda kv: kv[1], reverse=True))
