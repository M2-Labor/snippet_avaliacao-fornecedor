"""Testes offline da avaliação de fornecedores."""

from __future__ import annotations

import pytest

from fornecedor import PESOS, avaliar, ranking, resumo

BASE = {"nome": "A", "escopo": 4, "prazo": 4, "qualidade": 4, "custo": 4, "aceite": 4}


def test_pesos_somam_um() -> None:
    """A soma dos pesos é 1."""
    assert round(sum(PESOS.values()), 6) == 1.0


def test_avaliar_nota_maxima() -> None:
    """Notas 5 em tudo resultam em 5 e aprovado."""
    r = avaliar({**BASE, "escopo": 5, "prazo": 5, "qualidade": 5, "custo": 5, "aceite": 5})
    assert r["nota"] == 5.0
    assert r["classificacao"] == "aprovado"


def test_avaliar_nota_ponderada() -> None:
    """Nota 4 em tudo resulta em 4 e aprovado."""
    r = avaliar(BASE)
    assert r["nota"] == 4.0
    assert r["classificacao"] == "aprovado"


def test_atencao_entre_3_e_4() -> None:
    """Nota 3,2 fica em atenção."""
    r = avaliar({**BASE, "escopo": 3, "prazo": 3, "qualidade": 4, "custo": 3, "aceite": 3})
    assert r["classificacao"] == "atencao"


def test_reprovado_abaixo_de_3() -> None:
    """Notas baixas resultam em reprovado."""
    r = avaliar({**BASE, "escopo": 2, "prazo": 2, "qualidade": 2, "custo": 2, "aceite": 2})
    assert r["classificacao"] == "reprovado"


def test_criterio_ausente() -> None:
    """Critério ausente levanta ValueError."""
    with pytest.raises(ValueError, match="critério ausente"):
        avaliar({"nome": "A", "escopo": 4})


def test_nota_fora_da_faixa() -> None:
    """Nota > 5 levanta ValueError."""
    with pytest.raises(ValueError, match="fora de 0"):
        avaliar({**BASE, "escopo": 6})


def test_sem_nome() -> None:
    """Fornecedor sem nome levanta ValueError."""
    with pytest.raises(ValueError, match="nome"):
        avaliar({**BASE, "nome": ""})


def test_ranking_ordena_e_resumo_conta() -> None:
    """Ranking ordena por nota e resumo agrupa classificações."""
    fornecedores = [
        {**BASE, "nome": "Bom", "escopo": 5, "prazo": 5, "qualidade": 5, "custo": 5, "aceite": 5},
        {**BASE, "nome": "Ruim", "escopo": 1, "prazo": 1, "qualidade": 1, "custo": 1, "aceite": 1},
    ]
    ranqueados = ranking(fornecedores)
    assert [r["nome"] for r in ranqueados] == ["Bom", "Ruim"]
    assert resumo(ranqueados) == {"aprovado": 1, "atencao": 0, "reprovado": 1}
