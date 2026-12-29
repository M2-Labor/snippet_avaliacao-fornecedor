"""Avaliação de fornecedores de tecnologia por critérios ponderados.

Cobre o acompanhamento de fornecedores: escopo, prazo, qualidade, custo e
critérios de aceite, com nota 0–5, média ponderada, classificação e ranking.
Stdlib only.
"""

from __future__ import annotations

from collections.abc import Iterable
from typing import Any

PESOS: dict[str, float] = {
    "escopo": 0.25,
    "prazo": 0.20,
    "qualidade": 0.25,
    "custo": 0.15,
    "aceite": 0.15,
}


def avaliar(fornecedor: dict[str, Any]) -> dict[str, Any]:
    """Calcula a nota ponderada e a classificação de um fornecedor.

    Args:
        fornecedor: Dicionário com ``nome`` e notas 0–5 para cada critério de
            ``PESOS``.

    Returns:
        Dicionário com ``nome``, ``nota``, ``classificacao`` e ``criterios``.

    Raises:
        ValueError: Se ``nome`` faltar ou alguma nota estiver fora de 0–5.
    """
    nome = fornecedor.get("nome")
    if not nome:
        raise ValueError("fornecedor sem nome")

    nota = 0.0
    for criterio, peso in PESOS.items():
        valor = fornecedor.get(criterio)
        if valor is None:
            raise ValueError(f"critério ausente: {criterio}")
        if not 0 <= float(valor) <= 5:
            raise ValueError(f"nota fora de 0–5 em {criterio}: {valor}")
        nota += float(valor) * peso

    nota = round(nota, 2)
    if nota >= 4.0:
        classificacao = "aprovado"
    elif nota >= 3.0:
        classificacao = "atencao"
    else:
        classificacao = "reprovado"

    return {
        "nome": str(nome),
        "nota": nota,
        "classificacao": classificacao,
        "criterios": {c: float(fornecedor[c]) for c in PESOS},
    }


def ranking(fornecedores: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    """Ordena fornecedores por nota decrescente.

    Args:
        fornecedores: Lista de fornecedores avaliáveis.

    Returns:
        Lista de avaliações ordenada por nota (empate: nome).
    """
    avaliados = [avaliar(f) for f in fornecedores]
    avaliados.sort(key=lambda x: (-float(x["nota"]), str(x["nome"])))
    return avaliados


def resumo(avaliados: Iterable[dict[str, Any]]) -> dict[str, int]:
    """Conta avaliações por classificação.

    Args:
        avaliados: Saída de :func:`avaliar` ou :func:`ranking`.

    Returns:
        Dicionário classificação -> quantidade.
    """
    contagem: dict[str, int] = {"aprovado": 0, "atencao": 0, "reprovado": 0}
    for item in avaliados:
        chave = str(item["classificacao"])
        contagem[chave] = contagem.get(chave, 0) + 1
    return contagem
