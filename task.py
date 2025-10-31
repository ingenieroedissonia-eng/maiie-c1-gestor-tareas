# /project/manager.py
from task import Task 

class TaskManager:
    """
    VERSION C1: Gestiona la colección de objetos Task (lista de tareas).
    Focus: Dominar la composición OOP y validación básica.
    """
    def __init__(self):
        # Mantenemos la inicialización simple para C1
        self.tareas = []
        self.siguiente_id = 1 

    def agregar_tarea(self, descripcion):
        # Adopción de mejora: Validación de entrada (práctica profesional)
        if not descripcion or not descripcion.strip():
            raise ValueError("La descripción de la tarea no puede estar vacía.")

        nueva_tarea = Task(self.siguiente_id, descripcion.strip())
        self.tareas.append(nueva_tarea)
        self.siguiente_id += 1
        
        # Devolvemos un string simple para C1 (simplificamos la salida)
        return f"Tarea {nueva_tarea.id} agregada."

    def mostrar_tareas(self):
        if not self.tareas:
            return "No hay tareas pendientes. ¡Tiempo libre!"
        
        salida = "--- TAREAS PENDIENTES ---\n"
        for tarea in self.tareas:
            salida += f"{tarea}\n"
        return salida