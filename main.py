# /project/main.py
from manager import TaskManager # Importamos el motor

def run_app():
    """
    Función principal que corre la aplicación CLI.
    """
    # 1. Creamos una instancia (un objeto vivo) de nuestro motor
    manager = TaskManager()
    
    print("Bienvenido al Gestor de Tareas M.A.I.I.E. (C1)")
    
    while True:
        # 2. Mostramos el menú de opciones
        print("\n--- MENÚ ---")
        print("1. Agregar nueva tarea")
        print("2. Ver todas las tareas")
        print("3. Salir")
        
        opcion = input("Selecciona una opción (1, 2, 3): ")
        
        if opcion == "1":
            # --- Opción de Agregar ---
            descripcion = input("Escribe la descripción de la tarea: ")
            try:
                # 3. Llamamos al método del objeto manager
                resultado = manager.agregar_tarea(descripcion)
                print(resultado)
            except ValueError as e:
                # Capturamos el error de validación que programamos
                print(f"Error: {e}")
                
        elif opcion == "2":
            # --- Opción de Ver ---
            # 3. Llamamos al método del objeto manager
            print(manager.mostrar_tareas())
            
        elif opcion == "3":
            # --- Opción de Salir ---
            print("Gracias por usar el Gestor M.A.I.I.E. ¡Hasta pronto!")
            break # Rompe el bucle while y termina el programa
            
        else:
            print("Opción no válida. Por favor, intenta de nuevo.")

# --- Punto de entrada del programa ---
if __name__ == "__main__":
    """
    Esta construcción especial de Python significa:
    "Solo ejecuta la función run_app() si este archivo (main.py)
    es el que se está ejecutando directamente".
    """
    run_app()