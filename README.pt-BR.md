<p align="center"><img src="assets/demo.gif" alt="ARA 1874 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1874 logo" width="120"></p>

# ARA 1874 — Mountain Pass Planner

**Aberturas, inclinações e risco de neve em cada curva — antes de subir.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1874/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1874 planeja travessias de passos de montanha: pontua cada passo por inclinação, altitude, extensão e risco de neve, estima o tempo de subida, sinaliza passos fechados ou íngremes e escolhe a travessia aberta mais suave.

- Dark premium dashboard with its own switchback road hero, accent `#a78bfa`
- Trilingual interface EN (default) / PT / ES with selector and saved preference
- CLI (`demo`, `plan`, `grafico`, `serve`, `--version`) + local JSON API
- Deterministic offline demo, zero dependencies, standard library only (Python)

## Interface

![ARA 1874](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

```bash
./bin/ara1874 demo
./bin/ara1874 plan exemplo/passes.json
./bin/ara1874 grafico assets/grafico.svg
./bin/ara1874 serve   # http://127.0.0.1:18740
make check
```

## Demo determinística

```text
ARA 1874 — Mountain Pass Planner (demo, 2026-12-18)
- Colo Alto              score  87.4  hard      2757 m · 9.5% · 24 km · snow 35 · ~63 min · open
- Passo Verde            score  64.0  ok        2104 m · 7.2% · 18 km · snow 20 · ~41 min · open
- Serra Branca           score 100.0  hard      3120 m · 11.8% · 31 km · snow 72 · ~97 min · seasonal
- Vale Fundo             score  46.4  ok        1640 m · 5.4% · 14 km · snow 8 · ~29 min · open
- Crista Norte           score 100.0  closed    2890 m · 10.6% · 27 km · snow 64 · ~77 min · closed
Best: Vale Fundo · 3120 m · 8.5% · warnings: closed_pass, high_snow, steep
```

## Exemplo de entrada

See [`exemplo/passes.json`](exemplo/passes.json). Dados fictícios e fixos (data de referência 2026-12-18), totalmente offline. Edite o JSON e passe ao comando `plan`, ou envie via POST para `/api/plan`.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1874","porta":18740}` |
| GET | `/api/demo` | resultado da demo determinística |
| POST | `/api/plan` | planeja a partir de JSON como o exemplo |

## Testes

```bash
make check
```

Os testes cobrem o núcleo de domínio, a API local, a interface trilíngue (dicionários EN/PT/ES com chaves idênticas, seletor, preferência salva, inglês padrão) e estes três READMEs linkados entre si.

## Privacidade

Local e privado por desenho: o servidor escuta só em `127.0.0.1`, sem conta, sem telemetria, sem CDN e sem requisição externa. Seus dados nunca saem desta máquina.

## Limites honestos

Apenas ajuda de planejamento: aberturas e neve mudam rápido. Confira sempre o órgão rodoviário oficial e a meteorologia antes de dirigir; nunca dependa desta ferramenta para decisões de segurança.

## Licença

MIT — veja [LICENSE](LICENSE). Copyright (c) 2026 allyxzs.
