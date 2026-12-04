# IndexUNI · Calidad de Software (SW707, semanas 12–14)

Mini-proyecto con el código de ejemplo de 2 temas por semana. Correr todo: `pip install -r requirements.txt` y `pytest`.

| Semana | Tema | Dónde está |
|---|---|---|
| 12 | Tests de caracterización | `semana12_refactorizacion/tests/test_caracterizacion.py` (congela `legacy/notas_legacy.py`) |
| 12 | Strangler Fig | `semana12_refactorizacion/fachada.py` + `nuevo/notas_nuevo.py` + `tests/test_strangler.py` |
| 13 | Pirámide de pruebas | `semana13_verificacion/tests/test_piramide.py` (`pytest -m unit/integration/e2e`) |
| 13 | FIRST y AAA | `semana13_verificacion/tests/test_first_aaa.py` |
| 14 | Trunk-Based vs GitFlow | `semana14_ci_cd/src/feature_flags.py` + `TRUNK_VS_GITFLOW.md` |
| 14 | Integración continua | `.github/workflows/ci.yml` |

Orden sugerido para explicar: leer el docstring de cada archivo (arriba explica la idea) y luego correr `pytest -v`.
