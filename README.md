# IndexUNI · Calidad de Software (SW707, semanas 12–14)

Código de ejemplo con 2 temas por semana, repartido entre **Rafael** (semanas 12 y 13) y **Leonardo** (semanas 13 y 14).
Cada archivo empieza con un docstring que explica la idea, y el código lleva comentarios para seguirlo.

```bash
pip install -r requirements.txt
pytest -v            # corre todo (44 pruebas)
```

## Reparto y orden de exposición

| Orden | Semana | Expone | Tema | Carpeta |
|---|---|---|---|---|
| 1 | 12 | **Rafael** | Tests de caracterización | `rafael/semana12_caracterizacion` |
| 2 | 12 | **Rafael** | Strangler Fig | `rafael/semana12_strangler` |
| 3 | 13 | **Rafael** | FIRST y AAA | `rafael/semana13_first_aaa` |
| 4 | 13 | **Leonardo** | Pirámide de pruebas | `leonardo/semana13_piramide` |
| 5 | 14 | **Leonardo** | Integración continua (CI) | `leonardo/semana14_integracion_continua` + `.github/workflows/ci.yml` |
| 6 | 14 | **Leonardo** | Trunk-Based Development + feature flags | `leonardo/semana14_trunk_based` |

`codigo_base/` es el código compartido: `semana12/legacy` (código viejo), `semana12/nuevo` (refactor) y `semana13/` (dominio, repositorio SQLite, servicio y API).

---

# Guía de Rafael (semanas 12 y 13)

## 1. Semana 12 · Tests de caracterización
**Archivo:** `rafael/semana12_caracterizacion/test_caracterizacion.py` (congela `codigo_base/semana12/legacy/notas_legacy.py`)

**Qué explicar**
1. El problema: el legacy calcula la nota final, nadie sabe todas sus reglas y queremos refactorizarlo sin romperlo.
2. Idea clave: no probamos "lo que debería hacer", sino **lo que hace hoy**. Se ejecuta el legacy y se copia su salida a una tabla (`CASOS_NOTA`).
3. Incluso se congelan sus rarezas: la asistencia se evalúa **antes** que "sin datos" (`([], 15, 15, 50)` da `inhabilitado`).
4. Los mismos casos se le exigen al código nuevo (`test_nuevo_respeta_la_caracterizacion`): si pasa, el refactor es seguro.

**Frase para cerrar:** "Refactorizar sin pruebas no es ingeniería, es adivinanza."
**Demo:** `pytest rafael/semana12_caracterizacion -v`

## 2. Semana 12 · Strangler Fig
**Archivos:** `rafael/semana12_strangler/fachada.py` y `test_strangler.py` (con `codigo_base/semana12/legacy` y `nuevo`)

**Qué explicar**
1. Migrar un sistema legacy **de a poco**, no de golpe (Big Bang).
2. La fachada es la única puerta: el sistema llama a `fachada.py`, nunca al legacy ni al nuevo directo.
3. El set `MIGRADAS` decide qué función va al código nuevo. Las 3 fases: **T1** vacío (todo legacy), **T2** una función migrada, **T3** todas migradas (se borra el legacy).
4. **Rollback:** si el nuevo falla, vaciar `MIGRADAS` devuelve el legacy al instante.
5. Mostrar el refactor en `nuevo/notas_nuevo.py`: Extract Method, constantes con nombre y una tabla en vez del if/elif largo.

**Demo:** `pytest rafael/semana12_strangler -v`

## 3. Semana 13 · FIRST y AAA
**Archivo:** `rafael/semana13_first_aaa/test_first_aaa.py` (prueba `codigo_base/semana13/dominio.py`)

**Qué explicar**
1. **FIRST** (cómo debe ser una buena prueba), está en el docstring: Fast, Independent, Repeatable, Self-validating, Timely.
2. **AAA** (cómo se escribe): mostrar `test_promedio_ponderado_caso_normal` con sus comentarios `# Arrange`, `# Act`, `# Assert`.
3. Casos límite con `@pytest.mark.parametrize`: lista vacía, pesos que no suman 1, notas fuera de 0–20.
4. Por qué es rápida: el dominio es lógica pura, sin base de datos ni red.

**Demo:** `pytest -m unit -v`

---

# Guía de Leonardo (semanas 13 y 14)

## 4. Semana 13 · Pirámide de pruebas
**Archivo:** `leonardo/semana13_piramide/test_piramide.py`

**Qué explicar**
1. La pirámide: **muchas** unitarias (rápidas y baratas, las que mostró Rafael), **algunas** de integración, **pocas** E2E (lentas y caras).
2. Integración: `ServicioNotas` + SQLite real en memoria (no un doble).
3. E2E: se levanta la API por HTTP real en un puerto libre y se hacen requests de verdad (el fixture `url_api`).
4. Se corren por capas con marcas: `pytest -m unit`, `-m integration`, `-m e2e`.

**Demo:** `pytest -m integration -v` y luego `pytest -m e2e -v`

## 5. Semana 14 · Integración continua
**Archivo:** `.github/workflows/ci.yml` (guía en `leonardo/semana14_integracion_continua/README.md`)

**Qué explicar (leer el YAML de arriba hacia abajo)**
1. `on: push / pull_request`: cuándo arranca la "cinta transportadora".
2. `runs-on: ubuntu-latest`: máquina limpia y efímera, adiós "funciona en mi máquina".
3. Pasos en orden: checkout → instalar Python → instalar dependencias → pruebas unitarias → integración → E2E (las capas de la pirámide).
4. **Fail-Fast:** si un paso falla, los siguientes no corren y el PR queda en rojo.
5. Mostrar la pestaña **Actions** del repo con la ejecución en verde.

## 6. Semana 14 · Trunk-Based Development
**Archivos:** `leonardo/semana14_trunk_based/feature_flags.py`, `test_feature_flags.py`, `TRUNK_VS_GITFLOW.md`

**Qué explicar**
1. Comparar con el diagrama de `TRUNK_VS_GITFLOW.md`: GitFlow tiene ramas largas y *merge hell*; Trunk-Based integra a `main` varias veces al día.
2. ¿Y el código a medias? Entra a `main` **apagado** detrás de un feature flag.
3. Demo en vivo: `ranking()` usa v1 por defecto; con `FLAG_RANKING_V2=1` usa v2 (desempata por menos faltas).
4. Conecta con el CI de recién: el CI corre sobre `main`, por eso la integración tiene que ser frecuente.

**Demo:** `pytest leonardo/semana14_trunk_based -v`

---

## Estructura

```
rafael/     semana12_caracterizacion · semana12_strangler · semana13_first_aaa
leonardo/   semana13_piramide · semana14_integracion_continua · semana14_trunk_based
codigo_base/  semana12 (legacy + nuevo) · semana13 (dominio, repositorio, servicio, api)
.github/workflows/ci.yml
```
