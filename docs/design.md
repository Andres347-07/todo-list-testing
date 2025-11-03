# Diseño del Sistema de Gestión de Tareas

## Modelo de Clases

**Task**
- id: int  
- title: str  
- priority: Enum  
- status: Enum  

**TaskManager**
- add_task(task)
- update_task(task_id, new_status)
- get_by_status(status)

## Principios Aplicados

- **SOLID:** Cada clase tiene una única responsabilidad.
- **KISS:** Diseño simple y legible.
- **DRY:** No se repite lógica.
- **YAGNI:** Solo se implementan funciones necesarias.

## Estrategia de Testing

- **TDD:** Cada método fue diseñado a partir de un test que inicialmente falló.
- **Cobertura esperada:** >80%
- **Tipos de prueba:**
  - Unitarias → `test_task.py`
  - Integración → `test_manager.py`
