# Trunk-Based Development vs GitFlow (Semana 14)

```
GitFlow (ramas largas)                      Trunk-Based (lo que usamos)

main    ──●───────────────●──►              main ─●─●─●─●─●─●─●─●─►
develop ──●──●────●───●───●──►                     ╲╱ ╲╱  ╲╱         (ramas de horas, no de semanas)
feature     ╲_______╱     (semanas)
hotfix                ╲_╱
```

| | GitFlow | Trunk-Based |
|---|---|---|
| Duración de ramas | días o semanas | horas |
| Integración | tardía, en bloque | varias veces al día |
| Riesgo | *merge hell* | conflictos chicos |
| Código a medias | vive en la rama | vive en `main`, **apagado con feature flag** |
| Encaja con CI | no (se integra tarde) | sí: el CI corre sobre `main` |

## Cómo lo aplicamos en este repo
1. Commits pequeños directo a `main` o ramas que viven < 1 día, con PR.
2. Cada push/PR dispara `.github/workflows/ci.yml` (si falla, no se mezcla).
3. Lo incompleto entra apagado: ver `src/feature_flags.py` (`FLAG_RANKING_V2`).
4. Si el build se rompe, arreglarlo es prioridad máxima.
