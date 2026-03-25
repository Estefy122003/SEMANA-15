class Tarea:
    def __init__(self, descripcion):
        self.descripcion = descripcion
        self.completada = False

    def marcar_como_completada(self):
        self.completada = True

    def __str__(self):
        estado = "[Hecho]" if self.completada else "[Pendiente]"
        return f"{estado} {self.descripcion}"