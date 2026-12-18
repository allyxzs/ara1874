<p align="center"><img src="assets/demo.gif" alt="ARA 1874 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1874 logo" width="120"></p>

# ARA 1874 — Mountain Pass Planner

**Aperturas, pendientes y riesgo de nieve en cada curva — antes de subir.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1874/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1874 planifica cruces de puertos de montaña: puntúa cada puerto por pendiente, altitud, longitud y riesgo de nieve, estima el tiempo de subida, marca puertos cerrados o empinados y elige el cruce abierto más suave.

- Dark premium dashboard with its own switchback road hero, accent `#a78bfa`
- Trilingual interface EN (default) / PT / ES with selector and saved preference
- CLI (`demo`, `plan`, `grafico`, `serve`, `--version`) + local JSON API
- Deterministic offline demo, zero dependencies, standard library only (Python)

## Interfaz

![ARA 1874](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

```bash
./bin/ara1874 demo
./bin/ara1874 plan exemplo/passes.json
./bin/ara1874 grafico assets/grafico.svg
./bin/ara1874 serve   # http://127.0.0.1:18740
make check
```

## Demo determinista

```text
ARA 1874 — Mountain Pass Planner (demo, 2026-12-18)
- Colo Alto              score  87.4  hard      2757 m · 9.5% · 24 km · snow 35 · ~63 min · open
- Passo Verde            score  64.0  ok        2104 m · 7.2% · 18 km · snow 20 · ~41 min · open
- Serra Branca           score 100.0  hard      3120 m · 11.8% · 31 km · snow 72 · ~97 min · seasonal
- Vale Fundo             score  46.4  ok        1640 m · 5.4% · 14 km · snow 8 · ~29 min · open
- Crista Norte           score 100.0  closed    2890 m · 10.6% · 27 km · snow 64 · ~77 min · closed
Best: Vale Fundo · 3120 m · 8.5% · warnings: closed_pass, high_snow, steep
```

## Ejemplo de entrada

See [`exemplo/passes.json`](exemplo/passes.json). Datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión. Edita el JSON y pásalo al comando `plan`, o envíalo por POST a `/api/plan`.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1874","porta":18740}` |
| GET | `/api/demo` | resultado de la demo determinista |
| POST | `/api/plan` | planifica desde un JSON como el ejemplo |

## Pruebas

```bash
make check
```

Las pruebas cubren el núcleo de dominio, la API local, la interfaz trilingüe (diccionarios EN/PT/ES con claves idénticas, selector, preferencia guardada, inglés por defecto) y estos tres README enlazados entre sí.

## Privacidad

Local y privado por diseño: el servidor escucha solo en `127.0.0.1`, sin cuenta, sin telemetría, sin CDN y sin peticiones externas. Tus datos nunca salen de esta máquina.

## Límites honestos

Solo ayuda de planificación: aperturas y nieve cambian rápido. Consulta siempre la autoridad vial oficial y el servicio meteorológico antes de conducir; nunca dependas de esta herramienta para decisiones de seguridad.

## Licencia

MIT — ver [LICENSE](LICENSE). Copyright (c) 2026 allyxzs.
