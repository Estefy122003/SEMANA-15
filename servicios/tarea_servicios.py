from modelos.tarea import Tarea

class TareaServicio:
    def __init__(self):
        self._tareas = []

    def agregar_tarea(self, descripcion):
        if descripcion.strip():
            nueva_tarea = Tarea(descripcion)
            self._tareas.append(nueva_tarea)
            return True
        return False

    def completar_tarea(self, indice):
        if 0 <= indice < len(self._tareas):
            self._tareas[indice].marcar_como_completada()

    def eliminar_tarea(self, indice):
        if 0 <= indice < len(self._tareas):
            del self._tareas[indice]

    def obtener_todas(self):
        return self._tareas