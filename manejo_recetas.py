import json
import tkinter as tk
from config import *
from almacenamiento import Almacenamiento
from tkinter import ttk, messagebox


class ManejoDeRecetas:
    def ver_receta(self, recetas_tree):
        ''' Funcion que selecciona una receta y muestra su contenido '''
        if not recetas_tree.selection():
            messagebox.showerror("Error", "No se ha seleccionado ninguna receta")
            return

        self.seleccion = recetas_tree.selection()[0]
        self.id_receta = recetas_tree.item(self.seleccion)["values"]
        self.id_receta = self.id_receta[0]
        self.id_receta = str(self.seleccion)

        Almacenamiento.cargar_recetas(self, ARCHIVO_RECETAS)

        for receta in self.diccionario_recetas:
            if receta["id"] == self.id_receta:
                nombre = receta["nombre"]
                categoria = receta["categoria"]
                ingredientes = receta["ingredientes"]
                procedimientos = receta["procedimientos"]

        ventana_ver_receta = tk.Toplevel(self.root, bg=NEGRO)
        ventana_ver_receta.title("Receta")
        ventana_ver_receta.geometry(VENTANA_VER_RECETA)

        # Creacion de canvas para agregar un scrollbar.
        canvas = tk.Canvas(ventana_ver_receta,
                           borderwidth=0,
                           highlightthickness=0,
                           width=1000,
                           height=780,
                           bg=NEGRO)
        scrollbar = tk.Scrollbar(ventana_ver_receta,
                                 orient=tk.VERTICAL,
                                 command=canvas.yview)
        canvas.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        canvas.pack()
        frame_receta = tk.Frame(canvas, bg=NEGRO)
        canvas.create_window((0, 0), window=frame_receta, width=1000, anchor=tk.CENTER)
        frame_receta.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

        titulo_contenido_receta = tk.Label(frame_receta,
                                           font=(FONT, TAMAÑO_FUENTE_SUBTITULO+10),
                                           text=nombre)
        titulo_contenido_receta.config(bg=NEGRO, fg=BLANCO)

        contenido_receta = tk.Label(frame_receta,
                                    font=(FONT, TAMAÑO_FUENTE),
                                    text="Categoria: " + categoria + " \n\nIngredientes: \n\n• "+"\n• " .join(
                                        ingredientes) + " \n\nProcedimiento: \n\n" +  procedimientos,
                                          wraplength=950)
        contenido_receta.config(bg=NEGRO, fg=BLANCO)

        titulo_contenido_receta.pack(pady=10)
        contenido_receta.pack(pady=10)

    def eliminar_receta(self, recetas_tree):
        ''' Funcion que selecciona una receta y la elimina. '''
        if not recetas_tree.selection():
            messagebox.showerror("Error", "No se ha seleccionado ninguna receta")
            return

        self.respuesta = messagebox.askyesno("Confirmation",
                                             "¿Deseas eliminar la receta?")
        if self.respuesta:
            self.seleccion = recetas_tree.selection()[0]
            self.id_receta = recetas_tree.item(self.seleccion)["values"]
            self.id_receta = self.id_receta[0]
            self.id_receta = str(self.seleccion)

            Almacenamiento.cargar_recetas(self, ARCHIVO_RECETAS)

            for receta in self.diccionario_recetas:
                if receta["id"] == self.id_receta:
                    recetas_tree.delete(self.seleccion)
                    nueva_lista = [d for d in self.diccionario_recetas if d.get("id") != self.id_receta]

                    with open(ARCHIVO_RECETAS, "w") as f:
                        json.dump(nueva_lista, f, indent=4)

            messagebox.showinfo("Receta", "Receta eliminada correctamente.")

    def editar_receta(self, recetas_tree):
        ''' Funcion que muestra los datos de la receta seleccionada
            para poder editarlos'''
        if not recetas_tree.selection():
            messagebox.showerror("Error",
                                 "No se ha seleccionado ninguna receta")
            return

        seleccion = recetas_tree.selection()[0]
        nombre_receta = recetas_tree.item(seleccion)["values"]
        nombre_receta = nombre_receta[0]
        nombre_receta = str(nombre_receta)

        Almacenamiento.cargar_recetas(self, ARCHIVO_RECETAS)

        for receta in self.diccionario_recetas:
            if receta["nombre"] == nombre_receta:
                nombre = receta["nombre"]
                categoria = receta["categoria"]
                self.lista_ingredientes = receta["ingredientes"]
                self.procedimientos = receta["procedimientos"]

        self.ventana_editar = tk.Toplevel(self.root, bg=NEGRO)
        self.ventana_editar.title("Editar Receta")
        self.ventana_editar.geometry(VENTANA_VER_RECETA)

        self.ventana_editar.columnconfigure(0, weight=1)
        self.ventana_editar.columnconfigure(1, weight=1)

        self.columna_izquierda = tk.Frame(self.ventana_editar, bg=NEGRO)
        self.columna_derecha = tk.Frame(self.ventana_editar, bg=NEGRO)

        self.columna_izquierda.grid(row=0, column=0, sticky=tk.NSEW, padx=50)
        self.columna_derecha.grid(row=0, column=1, sticky=tk.NSEW, padx=50)

        # Creacion de canvas para agregar un scrollbar.
        canvas = tk.Canvas(self.columna_derecha,
                           borderwidth=0,
                           highlightthickness=0,
                           width=450,
                           height=780,
                           bg=NEGRO)
        scrollbar = tk.Scrollbar(self.columna_derecha,
                                 orient=tk.VERTICAL,
                                 command=canvas.yview)
        canvas.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        canvas.pack()
        self.frame_ingredientes = tk.Frame(canvas, bg=NEGRO)
        canvas.create_window((0, 0), window=self.frame_ingredientes, width=450, anchor=tk.W)
        self.frame_ingredientes.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

        self.botones_ingredientes = tk.LabelFrame(self.frame_ingredientes, bg=NEGRO)

        self.eliminar_ultimo_ingredientes = tk.Button(self.botones_ingredientes,
                                                      text="Eliminar ingrediente",
                                                      height=2,
                                                      width=15,
                                                      relief="raised",
                                                      bd=5,
                                                      activeforeground=BLANCO,
                                                      activebackground=NARANJA,
                                                      font=(FONT, TAMAÑO_FUENTE_BOTONES),
                                                      bg=NARANJA,
                                                      fg=BLANCO,
                                                      cursor="hand2",
                                                      command=lambda: ManejoDeRecetas.eliminar_ingredientes(
                                                            self))

        self.agregar_ingrediente = tk.Button(self.botones_ingredientes,
                                             text="Agregar ingrediente",
                                             height=2,
                                             width=15,
                                             relief="raised",
                                             bd=5,
                                             activeforeground=BLANCO,
                                             activebackground=NARANJA,
                                             font=(FONT, TAMAÑO_FUENTE_BOTONES),
                                             bg=NARANJA,
                                             fg=BLANCO,
                                             cursor="hand2",
                                             command=lambda: ManejoDeRecetas.agregar_nuevo_ingrediente(
                                                    self
                                                ))

        # Editar nombre
        self.ingresa_nombre = tk.Label(self.columna_izquierda,
                                       text="Nombre receta",
                                       bg=NEGRO,
                                       fg=BLANCO,
                                       height=2,
                                       width=14,
                                       font=(FONT, TAMAÑO_FUENTE_SUBTITULO))
        self.nombre = tk.Entry(self.columna_izquierda, width=30, font=(TAMAÑO_FUENTE))
        self.nombre.insert(tk.END, nombre)
        self.ingresa_nombre.grid(row=0, column=0)
        self.nombre.grid(row=1, column=0)

        # Editar categoria
        self.opciones_categorias = ["Desayunos", "Postres", "Plato principal"]
        self.menu_opciones_categorias = ttk.Combobox(self.columna_izquierda,
                                                     width=12,
                                                     values=self.opciones_categorias,
                                                     state="readonly",
                                                     font=(TAMAÑO_FUENTE_BOTONES))
        self.menu_opciones_categorias.set(categoria)
        self.ingresa_categoria = tk.Label(self.columna_izquierda,
                                          text="Categoria",
                                          bg=NEGRO,
                                          fg=BLANCO,
                                          height=2,
                                          width=14,
                                          font=(FONT, TAMAÑO_FUENTE_SUBTITULO))
        self.ingresa_categoria.grid(row=2, column=0, pady=5)
        self.menu_opciones_categorias.grid(row=3, column=0, pady=5)

        self.continuar_edicion = tk.Button(self.columna_izquierda,
                                           text="Continuar edicion",
                                           height=2,
                                           width=15,
                                           relief="raised",
                                           bd=5,
                                           activeforeground=BLANCO,
                                           activebackground=NARANJA,
                                           font=(FONT, TAMAÑO_FUENTE),
                                           bg=NARANJA,
                                           fg=BLANCO,
                                           cursor="hand2",
                                           command=lambda: ManejoDeRecetas.editar_procedimiento(
                                                    self,
                                                    self.procedimientos))
        self.continuar_edicion.grid(row=4, column=0, pady=100)

        # Editar ingredientes
        self.total_ingredientes = []
        self.ingresa_ingredientes = tk.Label(self.frame_ingredientes,
                                             text="Ingredientes",
                                             bg=NEGRO,
                                             fg=BLANCO,
                                             height=2,
                                             width=14,
                                             font=(FONT, TAMAÑO_FUENTE_SUBTITULO))

        self.row_i = 5
        numero_ingredientes = 0
        for i in self.lista_ingredientes:
            self.ingredientes = tk.Entry(self.frame_ingredientes, width=35, font=(TAMAÑO_FUENTE_BOTONES))
            self.ingredientes.insert(tk.END, self.lista_ingredientes[numero_ingredientes])
            self.total_ingredientes.append(self.ingredientes)
            self.ingresa_ingredientes.grid(row=4, column=1, pady=5)
            self.ingredientes.grid(row=self.row_i, column=1, pady=5)
            self.row_i += 1
            numero_ingredientes += 1

        self.botones_ingredientes.grid(row=50, column=1, pady=10)
        self.agregar_ingrediente.pack(side=tk.LEFT, pady=10, padx=3)
        self.eliminar_ultimo_ingredientes.pack(side=tk.LEFT, pady=10, padx=3)

    def editar_procedimiento(self, procedimientos):
        self.columna_izquierda.grid_forget()
        self.columna_derecha.grid_forget()
        # Editar procedimiento
        self.ingresa_procedimiento = tk.Label(self.ventana_editar,
                                              text="Procedimiento",
                                              bg=NEGRO,
                                              fg=BLANCO,
                                              height=2,
                                              width=14,
                                              font=(FONT, TAMAÑO_FUENTE_SUBTITULO))
        self.procedimiento = tk.Text(self.ventana_editar, height=25, width=53, font=(TAMAÑO_FUENTE_BOTONES))
        self.procedimiento.insert(tk.END, procedimientos)
        self.ingresa_procedimiento.grid(column=0, row=0, columnspan=2)
        self.procedimiento.grid(column=0, row=1, columnspan=2, pady=20)
        self.guardar_receta = tk.Button(self.ventana_editar,
                                        text="Guardar Receta",
                                        height=2,
                                        width=20,
                                        relief="raised",
                                        bd=5,
                                        activeforeground=BLANCO,
                                        activebackground=NARANJA,
                                        font=(FONT, TAMAÑO_FUENTE_BOTONES),
                                        bg=NARANJA,
                                        fg=BLANCO,
                                        cursor="hand2",
                                        command=lambda: Almacenamiento.guardar_datos_editados(
                                            self,
                                            self.recetas_tree,
                                            self.total_ingredientes,
                                            self.nombre,
                                            self.menu_opciones_categorias,
                                            self.procedimiento))

        self.guardar_receta.grid(column=0, row=2, columnspan=2, pady=20)

    def agregar_nuevo_ingrediente(self):
        self.row_n = len(self.total_ingredientes)+4
        self.ingredientes = tk.Entry(self.frame_ingredientes, width=35, font=(TAMAÑO_FUENTE_BOTONES))
        self.ingredientes.grid(row=self.row_n+1, column=1, pady=5)
        self.total_ingredientes.append(self.ingredientes)

    def eliminar_ingredientes(self):
        if self.total_ingredientes:
            self.ultimo_ingrediente = self.total_ingredientes.pop()
            self.ultimo_ingrediente.destroy()
