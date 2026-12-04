# Semana 14 · Integración continua (Leonardo)

El workflow vive en **`.github/workflows/ci.yml`** (GitHub solo lo detecta en esa ruta de la raíz).
Se lee de arriba a abajo: trigger (`on`) -> runner (`runs-on`) -> pasos fail-fast (instalar, unit, integration, e2e).
Ver la ejecución: pestaña **Actions** del repo después del push.
