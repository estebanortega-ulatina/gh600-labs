Título: Agregar prioridad a las tareas
Contexto: las tareas no tienen prioridad.
Qué hacer: campo `priority` (low|medium|high, default medium) y filtro en list_tasks.
Criterios de aceptación:
- [ ] add_task acepta priority opcional
- [ ] list_tasks(priority="high") filtra
- [ ] tests nuevos pasan y ruff no da errores
Fuera de alcance: persistencia.
