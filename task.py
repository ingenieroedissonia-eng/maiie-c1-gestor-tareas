# /project/task.py

class Task:
    """
    Representa una única tarea en nuestro gestor.
    """

    def __init__(self, id, descripcion):
        """
        El constructor de la clase. Inicializa los atributos.
        """
        self.id = id
        self.descripcion = descripcion
        self.completada = False  # Todas las tareas empiezan como no completadas

    def __str__(self):
        """
        Método mágico para obtener una representación en string (para imprimir).
        """
        estado = "[X]" if self.completada else "[ ]"
        return f"{estado} {self.id}: {self.descripcion}"

    def marcar_completa(self):
        """
        Modifica el estado interno del objeto a 'completada'.
        """
        self.completada = True