![RGL Self-Improvement](docs/banner.svg)

# RGL Self-Improvement
**Learn from outcomes, not assumptions.**

[Polski](README.pl.md) · [MIT](LICENSE) · [Validation](docs/VALIDATION.md)

Evidence-bound binary forecast calibration, derived from the RGL learning loop. No autonomous execution.

![Illustrated evidence flow](docs/flow.svg)

## Quick start

Python 3.9+, standard library only.

    git clone https://github.com/RGL-Ai-Lab/RGL-Self-Improvement.git
    cd RGL-Self-Improvement
    python3 learning.py examples/decisions.json --now 180

The bundled example is synthetic; explicit time makes it reproducible. For actual inputs omit --now. Inspect the example schema and tests before integration.

## Scope and limitations

Offline library: checks SHA-256 bindings and chronology, excludes late and unresolved outcomes from Brier score. Hash agreement establishes content identity, not truth or independent authorship. Small samples are descriptive only. No model calls, code changes or action permissions.

## Tests

    python3 -m unittest -v

Version 0.1.0 — standalone extraction, not the private RGL production system.

[RGL Open Source](https://github.com/RGL-Ai-Lab) · [YouTube](https://www.youtube.com/channel/UCF1jxJh6JCfRQazdSQlh79g) · [Patronite](https://patronite.pl/retrogaminglab)
