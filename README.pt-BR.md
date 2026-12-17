<p align="center"><img src="assets/demo.gif" alt="ARA 1110 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1110 logo" width="120"></p>

# ARA 1110 — Companheiro de Movimento Diário

**Sua semana de movimento cotidiano num anel azul elétrico — só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1110/actions/workflows/ci.yml/badge.svg)

> ARA 1110 · Companheiro de Movimento Diário — acompanha rotinas e cuidados de movimento diário (família ARA 11xx)

## O que faz

O ARA 1110 acompanha sua rotina de movimento diário: a partir de registros que você fornece (data, passos, minutos ativos, pausas de ficar sentado, minutos de alongamento leve, copos de água), resume a semana — minutos ativos e passos totais, dias ativos, sequência de dias, pausas totais, melhor dia — e enche um anel de atividade em direção a uma meta pessoal (`goal_minutes`) que você mesmo define. Também mostra lembretes gerais e leves de pausas, alongamento e hidratação.

- Anel de atividade azul elétrico sobre preto-azulado, passos/minutos grandes, pílulas de dias clicáveis
- Cartões de indicadores da semana e barras de minutos, painel de vidro
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline

## Interface

![ARA 1110](assets/print.png)

## Gráfico gerado pelo próprio código

![gráfico](assets/grafico.svg)

## Como rodar

Sem dependências externas. Python 3, só biblioteca padrão.

```bash
./bin/ara1110 demo
./bin/ara1110 demo --lang pt        # também --lang es
./bin/ara1110 semana exemplo/semana.json
./bin/ara1110 grafico assets/grafico.svg
./bin/ara1110 serve   # http://127.0.0.1:11100
make check
```

## Demo determinística

```text
ARA 1110 — Daily Movement Companion (demo, 2026-12-17)
- 2026-12-11    4200 steps    18 active min  3 breaks  5 stretch min  5 water  ring 60%
- 2026-12-17    5600 steps    28 active min  4 breaks  6 stretch min  6 water  ring 93.3%
211 min · 44400 steps · 7/7 active days · streak 7 · 32 breaks · reminders: none
```

## Exemplo de entrada

Veja [`exemplo/semana.json`](exemplo/semana.json) — dados fictícios e fixos (data de referência 2026-12-17), totalmente offline. Formato: `{"goal_minutes":30,"records":[{"date":"2026-12-17","steps":5600,"active_minutes":28,"breaks":4,"stretch_minutes":6,"water_glasses":6}]}`.

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1110","porta":11100}` |
| GET | `/api/demo` | resumo da semana demo determinística |
| POST | `/api/semana` | resume `{"goal_minutes":30,"records":[...]}` |

## Testes

```bash
make test
make check   # testes + diff do gráfico byte a byte + demo + exemplo
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Este companheiro só organiza registros de movimento que você fornece e oferece lembretes gerais de rotina. **Não** substitui profissional de saúde e **não** dá diagnóstico nem prescrição. Se sentir dor, tontura, desconforto no peito ou qualquer sintoma, pare e procure ajuda profissional.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
