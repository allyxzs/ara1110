<p align="center"><img src="assets/demo.gif" alt="ARA 1110 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1110 logo" width="120"></p>

# ARA 1110 — Compañero de Movimiento Diario

**Tu semana de movimiento cotidiano en un anillo azul eléctrico — solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1110/actions/workflows/ci.yml/badge.svg)

> ARA 1110 · Companheiro de Movimento Diário — acompanha rotinas e cuidados de movimento diário (família ARA 11xx)

## Qué hace

ARA 1110 sigue tu rutina de movimiento diario: a partir de registros que tú aportas (fecha, pasos, minutos activos, pausas de estar sentado, minutos de estiramiento suave, vasos de agua), resume la semana — minutos activos y pasos totales, días activos, racha de días, pausas totales, mejor día — y llena un anillo de actividad hacia una meta personal (`goal_minutes`) que tú mismo defines. También muestra recordatorios generales y suaves de pausas, estiramiento e hidratación.

- Anillo de actividad azul eléctrico sobre negro azulado, pasos/minutos grandes, píldoras de días clicables
- Tarjetas de indicadores de la semana y barras de minutos, panel de cristal
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión

## Interfaz

![ARA 1110](assets/print.png)

## Gráfico generado por el propio código

![gráfico](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. Python 3, solo biblioteca estándar.

```bash
./bin/ara1110 demo
./bin/ara1110 demo --lang es        # también --lang pt
./bin/ara1110 semana exemplo/semana.json
./bin/ara1110 grafico assets/grafico.svg
./bin/ara1110 serve   # http://127.0.0.1:11100
make check
```

## Demo determinista

```text
ARA 1110 — Daily Movement Companion (demo, 2026-12-17)
- 2026-12-11    4200 steps    18 active min  3 breaks  5 stretch min  5 water  ring 60%
- 2026-12-17    5600 steps    28 active min  4 breaks  6 stretch min  6 water  ring 93.3%
211 min · 44400 steps · 7/7 active days · streak 7 · 32 breaks · reminders: none
```

## Ejemplo de entrada

Mira [`exemplo/semana.json`](exemplo/semana.json) — datos ficticios y fijos (fecha de referencia 2026-12-17), totalmente sin conexión. Formato: `{"goal_minutes":30,"records":[{"date":"2026-12-17","steps":5600,"active_minutes":28,"breaks":4,"stretch_minutes":6,"water_glasses":6}]}`.

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1110","porta":11100}` |
| GET | `/api/demo` | resumen de la semana demo determinista |
| POST | `/api/semana` | resume `{"goal_minutes":30,"records":[...]}` |

## Pruebas

```bash
make test
make check   # pruebas + diff del gráfico byte a byte + demo + ejemplo
```

## Privacidad

Funciona solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Este compañero solo organiza registros de movimiento que tú aportas y ofrece recordatorios generales de rutina. **No** sustituye a un profesional de la salud y **no** da diagnóstico ni prescripción. Si sientes dolor, mareo, molestia en el pecho o cualquier síntoma, detente y busca ayuda profesional.

## Licencia

MIT © 2026 allyxzs. Mira [LICENSE](LICENSE).
