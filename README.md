# Sistema de Gestión de Tareas (ToDo List)

## Descripción
Aplicación básica en Python que gestiona tareas, aplicando principios de **Clean Code, SOLID** y pruebas automatizadas bajo el enfoque **TDD (Test-Driven Development)**.

## Estructura
- `src/`: Código fuente
- `tests/`: Pruebas unitarias e integración
- `docs/`: Documentación técnica

## Ejecución de Tests
```bash
pytest --maxfail=1 --disable-warnings -q
coverage run -m pytest && coverage report -m
```

## Métricas de Calidad
- Cobertura: > 80%
- Complejidad ciclomática: < 10
- Duplicación: < 3%
- Code smells críticos: 0
