"""Demo offline da avaliação de fornecedores.

Uso::

    python run.py
"""

from __future__ import annotations

from fornecedor import ranking, resumo

FORNECEDORES = [
    {
        "nome": "Fornecedor A",
        "escopo": 4,
        "prazo": 3,
        "qualidade": 4,
        "custo": 3,
        "aceite": 4,
    },
    {
        "nome": "Fornecedor B",
        "escopo": 5,
        "prazo": 5,
        "qualidade": 5,
        "custo": 4,
        "aceite": 5,
    },
    {
        "nome": "Fornecedor C",
        "escopo": 2,
        "prazo": 2,
        "qualidade": 3,
        "custo": 4,
        "aceite": 2,
    },
]


def main() -> int:
    """Executa a demo e imprime o ranking.

    Returns:
        ``0`` em sucesso.
    """
    ranqueados = ranking(FORNECEDORES)
    for posicao, item in enumerate(ranqueados, start=1):
        print(f"{posicao}. {item['nome']}: {item['nota']} ({item['classificacao']})")
    print("resumo:", resumo(ranqueados))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
