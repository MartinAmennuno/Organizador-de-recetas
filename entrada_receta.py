import tkinter as tk
from tkinter import ttk
from config import *
from almacenamiento import Almacenamiento
from manejo_recetas import ManejoDeRecetas


class entradaRecetas:
    def crear_ventana_entrada_de_receta(self):
        ''' Creacion de un frame para ingresar el nombre y
            la categoria de la receta. '''
        self.ventana_principal.pack_forget()
        self.ventana_recetas = tk.Frame(self.root, bg=NEGRO)
        self.ventana_recetas.pack()
        self.root.title("Ingresa tu receta")

        self.titulo_entrada_receta = tk.Label(self.ventana_recetas,
                                              text="Ingresa el nombre y la categoria",
                                              height=2,
                                              width=30,
                                              font=(FONT, TAMAÑO_FUENTE_SUBTITULO+5),
                                              bg=NEGRO,
                                              fg=BLANCO)

        self.titulo_entrada_receta.pack(pady=20)

        self.columna_1 = tk.Frame(self.ventana_recetas, bg=NEGRO)
        self.columna_2 = tk.LabelFrame(self.ventana_recetas,
                                       text="Botones",
                                       bg=NEGRO,
                                       fg=BLANCO,
                                       font=TAMAÑO_FUENTE)

        self.columna_2.pack(side=tk.BOTTOM)
        self.columna_1.pack(side=tk.BOTTOM)

        self.ingresa_nombre = tk.Label(self.columna_1,
                                       text="Nombre receta",
                                       height=2,
                                       width=14,
                                       font=(FONT, TAMAÑO_FUENTE_SUBTITULO),
                                       bg=NEGRO,
                                       fg=BLANCO)
        self.nombre = tk.Entry(self.columna_1, width=30, font=(TAMAÑO_FUENTE_BOTONES))
        self.ingresa_categoria = tk.Label(self.columna_1,
                                          text="Categoria",
                                          height=2,
                                          width=14,
                                          font=(FONT, TAMAÑO_FUENTE_SUBTITULO),
                                          bg=NEGRO,
                                          fg=BLANCO)
        self.opciones_categorias = ["Desayunos", "Postres", "Plato principal"]
        self.menu_opciones_categorias = ttk.Combobox(self.columna_1,
                                                     values=self.opciones_categorias,
                                                     state="readonly",
                                                     font=(TAMAÑO_FUENTE_BOTONES))
        self.menu_opciones_categorias.set("Elije una categoria")

        self.agregar_ingredientes = tk.Button(self.columna_2,
                                              text="Agregar ingredientes",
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
                                              command=lambda: entradaRecetas.crear_ventana_agregar_ingredientes(
                                                    self
                                                ))
        self.salir_pantalla_principal = tk.Button(self.columna_2,
                                                  text="Salir",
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
                                                  command=self.mostrar_pantalla_principal)

        self.ingresa_nombre.pack(pady=(10, 20))
        self.nombre.pack(pady=(10, 30))
        self.ingresa_categoria.pack(pady=(50, 20))
        self.menu_opciones_categorias.pack(pady=(10, 280))
        self.agregar_ingredientes.pack(side=tk.LEFT, pady=10, padx=50)
        self.salir_pantalla_principal.pack(side=tk.LEFT, pady=10, padx=50)

    def crear_ventana_agregar_ingredientes(self):
        ''' Creacion de la ventana para agregar cantidad y
                nombre de ingredientes. '''
        self.ventana_recetas.pack_forget()
        self.ventana_ingredientes = tk.Frame(self.root, bg=NEGRO)
        self.ventana_ingredientes.pack()
        self.root.title("Ingresa los ingredientes")

        # Creacion de canvas para agregarle un scrollbar
        canvas = tk.Canvas(self.ventana_ingredientes, highlightthickness=0, width=1000, height=700, bg=NEGRO)
        scrollbar = tk.Scrollbar(self.ventana_ingredientes, orient=tk.VERTICAL, command=canvas.yview)
        canvas.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        canvas.pack()
        self.frame_ingredientes = tk.Frame(canvas, bg=NEGRO)
        canvas.create_window((0, 0), window=self.frame_ingredientes, width=1000, anchor=tk.CENTER)
        self.frame_ingredientes.bind("<Configure>", lambda e:canvas.configure(scrollregion=canvas.bbox("all")))

        self.total_ingredientes = []

        self.ingresa_ingredientes = tk.Label(self.frame_ingredientes,
                                             text="Ingredientes",
                                             height=2,
                                             width=14,
                                             font=(FONT, TAMAÑO_FUENTE_SUBTITULO),
                                             bg=NEGRO,
                                             fg=BLANCO)

        self.ingredientes = tk.Entry(self.frame_ingredientes, width=35, font=(TAMAÑO_FUENTE_BOTONES))
        self.total_ingredientes.append(self.ingredientes)

        self.botones_ingredientes = tk.LabelFrame(self.root, bg=NEGRO)

        self.boton_restar_ingredientes = tk.Button(self.botones_ingredientes,
                                                   text="Eliminar ingrediente",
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
                                                   command=lambda:ManejoDeRecetas.eliminar_ingredientes(
                                                            self))

        self.agregar_procedimiento = tk.Button(self.botones_ingredientes,
                                               text="Agregar procedimiento",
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
                                               command=lambda: entradaRecetas.crear_ventana_agregar_procedimiento(
                                                    self
                                                ))

        self.guardar_ingrediente = tk.Button(self.botones_ingredientes,
                                             text="Agregar ingrediente",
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
                                             command=lambda: entradaRecetas.agregar_un_ingrediente(
                                                    self
                                                ))

        self.salir_pantalla_principal = tk.Button(self.botones_ingredientes,
                                                  text="Salir",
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
                                                  command=self.mostrar_pantalla_principal)

        self.botones_ingredientes.pack(side=tk.BOTTOM, pady=10)
        self.ingresa_ingredientes.pack()
        self.ingredientes.pack(padx=5, pady=5)
        self.agregar_procedimiento.pack(side=tk.LEFT, padx=10, pady=10)
        self.guardar_ingrediente.pack(side=tk.LEFT, padx=10, pady=10)
        self.boton_restar_ingredientes.pack(side=tk.LEFT, padx=10, pady=10)
        self.salir_pantalla_principal.pack(side=tk.LEFT, padx=10, pady=10)

    def agregar_un_ingrediente(self):
        self.ingredientes = tk.Entry(self.frame_ingredientes, width=35, font=(TAMAÑO_FUENTE_BOTONES))
        self.ingredientes.pack(padx=5, pady=5)
        self.total_ingredientes.append(self.ingredientes)

    def crear_ventana_agregar_procedimiento(self):
        ''' Creacion de un frame para ingresar el
            procedimiento de la receta '''
        self.ventana_ingredientes.pack_forget()
        self.botones_ingredientes.pack_forget()
        self.ventana_procedimiento = tk.Frame(self.root, bg=NEGRO)
        self.ventana_procedimiento.pack()
        self.root.title("Ingresa el procedimiento")

        self.ingresa_procedimiento = tk.Label(self.ventana_procedimiento,
                                              text="Procedimiento",
                                              height=2,
                                              width=14,
                                              font=(FONT, TAMAÑO_FUENTE_SUBTITULO+5),
                                              bg=NEGRO,
                                              fg=BLANCO)
        self.procedimiento = tk.Text(self.ventana_procedimiento,
                                     height=28,
                                     width=60,
                                     font=(TAMAÑO_FUENTE))
        self.guardar_receta = tk.Button(self.ventana_procedimiento,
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
                                        command=lambda: Almacenamiento.guardar_datos(
                                            self, 
                                            self.total_ingredientes,
                                            self.nombre, 
                                            self.menu_opciones_categorias, 
                                            self.procedimiento))

        self.salir_pantalla_principal = tk.Button(self.ventana_procedimiento,
                                                  text="Salir",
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
                                                  command=self.mostrar_pantalla_principal)

        self.ingresa_procedimiento.pack(pady=10)
        self.procedimiento.pack(pady=5)
        self.guardar_receta.pack(side=tk.LEFT, pady=15, padx=65)
        self.salir_pantalla_principal.pack(side=tk.LEFT, pady=15, padx=65)
