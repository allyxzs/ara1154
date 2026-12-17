<p align="center"><img src="assets/logo.svg" width="110" alt="ARA 1154 logo"></p>

# ARA 1154 — Senior Plan

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

> Small steps, week by week: gradual plans that respect the person's pace.

## What it does

Builds a gradual week-by-week plan from a baseline to a target (for example daily walking minutes), with capped weekly increases and milestone weeks.

![Screenshot](assets/print.png)

![Chart](assets/grafico.svg)

## Demo (offline, fixed fictional data)

```bash
./bin/ara1154 demo
# {"goal":"daily walking minutes","weekly":[10,13,16,19,21,24,27,30],"milestones":[4,8]}
```

## Run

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

## Tests

```bash
make check
```

Tests cover the core logic, the three interface languages (equivalent EN/PT/ES dictionaries, selector, saved preference) and that the three READMEs exist and link to each other.

## Privacy

Local and private: binds only to `127.0.0.1:11540`, standard library only, zero dependencies, no cloud, no CDN, no telemetry. Your data never leaves your machine.

## Honest limits

Honest limit: this tool organizes information only and does not replace a health professional. For symptoms, medication or emergencies, seek qualified care. Scores, averages and plans are simple organizational aids based only on the numbers you type in; they are not a diagnosis, prescription or medical assessment.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
