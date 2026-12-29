# avaliacao-fornecedor

![Banner](assets/banner.svg)

[![CI](https://github.com/M2-Labor/snippet_avaliacao-fornecedor/actions/workflows/ci.yml/badge.svg)](https://github.com/M2-Labor/snippet_avaliacao-fornecedor/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE) ![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white) ![Tests](https://img.shields.io/badge/tests-9%20passed-brightgreen)

Avaliação de fornecedores de tecnologia por critérios ponderados: escopo,
prazo, qualidade, custo e aceite. Gera nota, classificação e ranking.
Stdlib only — zero dependências externas.

## Como rodar

```bash
python run.py
```

Testes:

```bash
python -m pytest -q --cov=fornecedor --cov-report=term
```

## O que prova

- **Critérios de aceite explícitos** (pesos somam 1) e nota 0–5 validada
- Classificação: aprovado (≥ 4), atenção (≥ 3), reprovado (< 3)
- Ranking determinístico e resumo por classificação
- 9 testes offline

## Output real

```text
$ python run.py
1. Fornecedor B: 4.85 (aprovado)
2. Fornecedor A: 3.65 (atencao)
3. Fornecedor C: 2.55 (reprovado)
resumo: {'aprovado': 1, 'atencao': 1, 'reprovado': 1}
```

## Limitação

Pontuação manual; não integra com contratos nem notas fiscais. Próximo passo:
carregar avaliações de CSV/ERP e incluir histórico por pregão/licitação.

## Estrutura

```text
fornecedor.py     # notas ponderadas, classificação e ranking
run.py            # demo offline
test_fornecedor.py
```
