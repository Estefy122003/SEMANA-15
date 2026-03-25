import tkinter as tk
from tkinter import messagebox
from servicios.tarea_servicios import TareaServicio

class AppTkinter:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestor de Tareas - Semana 15")
        self.root.geometry("450x500")
        
        self.servicio = TareaServicio()

        # Entrada
        tk.Label(root, text="Nueva Tarea:", font=("Arial", 10, "bold")).pack(pady=(10, 0))
        self.entrada = tk.Entry(root, font=("Arial", 12))
        self.entrada.pack(pady=10, padx=20, fill=tk.X)
        
        # EVENTO TECLADO: Enter para añadir
        self.entrada.bind("<Return>", lambda event: self.btn_agregar())

        # Botones
        frame_botones = tk.Frame(root)
        frame_botones.pack(pady=5)

        tk.Button(frame_botones, text="Añadir", command=self.btn_agregar, bg="#2ecc71", fg="white", width=10).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_botones, text="Eliminar", command=self.btn_eliminar, bg="#e74c3c", fg="white", width=10).pack(side=tk.LEFT, padx=5)

        # Listbox
        self.lista_visual = tk.Listbox(root, font=("Arial", 11))
        self.lista_visual.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)

        # EVENTO RATÓN: Doble clic para completar
        self.lista_visual.bind("<Double-1>", lambda event: self.btn_completar())

        # Botón para completar (CERRANDO PARÉNTESIS CORRECTAMENTE)
        tk.Button(root, text="Marcar como Completada", command=self.btn_completar, bg="#3498db", fg="white").pack(pady=10)

    def refrescar_lista(self):
        self.lista_visual.delete(0, tk.END)
        for tarea in self.servicio.obtener_todas():
            self.lista_visual.insert(tk.END, str(tarea))
            if tarea.completada:
                self.lista_visual.itemconfig(tk.END, fg="gray")

    def btn_agregar(self):
        if self.servicio.agregar_tarea(self.entrada.get()):
            self.refrescar_lista()
            self.entrada.delete(0, tk.END)

    def btn_completar(self):
        try:
            indice = self.lista_visual.curselection()[0]
            self.servicio.completar_tarea(indice)
            self.refrescar_lista()
        except IndexError:
            pass

    def btn_eliminar(self):
        try:
            indice = self.lista_visual.curselection()[0]
            self.servicio.eliminar_tarea(indice)
            self.refrescar_lista()
        except IndexError:
            messagebox.showwarning("Error", "Selecciona una tarea.")