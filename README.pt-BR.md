<p align="center"><img src="assets/logo.svg" width="110" alt="ARA 1154 logo"></p>

# ARA 1154 — Plano de Idosos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

> Passos pequenos, semana a semana: planos graduais que respeitam o ritmo da pessoa.

## O que faz

Monta um plano gradual semana a semana, do ponto de partida à meta (por exemplo, minutos de caminhada por dia), com aumentos semanais limitados e semanas de marco.

![Print](assets/print.png)

![Gráfico](assets/grafico.svg)

## Demo (offline, dados fictícios fixos)

```bash
./bin/ara1154 demo
# {"goal":"daily walking minutes","weekly":[10,13,16,19,21,24,27,30],"milestones":[4,8]}
```

## Como rodar

```bash
./bin/ara1154 serve          # http://127.0.0.1:11540
./bin/ara1154 plan exemplo/plano.json
./bin/ara1154 grafico assets/grafico.svg
./bin/ara1154 --version
```

The web interface is trilingual (EN default, PT, ES) with a visible selector; the choice is saved in localStorage.

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1154","porta":11540}`
- `GET /api/demo`
- `POST /api/plan` with the JSON shape of `exemplo/plano.json`

## Testes

```bash
make check
```

Tests cover the core logic, the three interface languages (equivalent EN/PT/ES dictionaries, selector, saved preference) and that the three READMEs exist and link to each other.

## Privacidade

Local and private: binds only to `127.0.0.1:11540`, standard library only, zero dependencies, no cloud, no CDN, no telemetry. Your data never leaves your machine.

## Limites honestos

Limite honesto: esta ferramenta só organiza informações e não substitui um profissional de saúde. Para sintomas, remédios ou emergências, procure atendimento qualificado. Scores, averages and plans are simple organizational aids based only on the numbers you type in; they are not a diagnosis, prescription or medical assessment.

## Licença

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
