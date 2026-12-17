<p align="center"><img src="assets/logo.svg" width="110" alt="ARA 1154 logo"></p>

# ARA 1154 — Plan para Mayores

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

> Pasos pequeños, semana a semana: planes graduales que respetan el ritmo de la persona.

## Qué hace

Crea un plan gradual semana a semana, desde el punto de partida hasta la meta (por ejemplo, minutos de caminata al día), con aumentos semanales limitados y semanas hito.

![Captura](assets/print.png)

![Gráfico](assets/grafico.svg)

## Demo (sin conexión, datos ficticios fijos)

```bash
./bin/ara1154 demo
# {"goal":"daily walking minutes","weekly":[10,13,16,19,21,24,27,30],"milestones":[4,8]}
```

## Cómo ejecutar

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

## Pruebas

```bash
make check
```

Tests cover the core logic, the three interface languages (equivalent EN/PT/ES dictionaries, selector, saved preference) and that the three READMEs exist and link to each other.

## Privacidad

Local and private: binds only to `127.0.0.1:11540`, standard library only, zero dependencies, no cloud, no CDN, no telemetry. Your data never leaves your machine.

## Límites honestos

Límite honesto: esta herramienta solo organiza información y no sustituye a un profesional de salud. Para síntomas, medicamentos o emergencias, busque atención cualificada. Scores, averages and plans are simple organizational aids based only on the numbers you type in; they are not a diagnosis, prescription or medical assessment.

## Licencia

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
