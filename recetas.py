import tkinter as tk
from tkinter import ttk
from config import *
from almacenamiento import Almacenamiento
from manejo_recetas import ManejoDeRecetas
from entrada_receta import entradaRecetas


class PantallaPrincipal:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Organizador recetas")
        self.root.attributes("-fullscreen", True)
        self.crear_ventana_inicial()
        self.root.configure(bg=NEGRO)
        self.imagen = None
        self.root.mainloop()

    def mostrar_pantalla_principal(self):
        for v in (
            getattr(self, "ventana_recetas", None),
            getattr(self, "ventana_ingredientes", None),
            getattr(self, "ventana_procedimiento", None),
            getattr(self, "botones_ingredientes", None),
            getattr(self, "recetas_tree", None),
            getattr(self, "botones_frame", None),
            getattr(self, "ventana_imagen", None)):
            if v:
                v.pack_forget()
        self.ventana_principal.pack()

    def crear_ventana_inicial(self):
        ''' Creacion de frame de la ventana principal y todos sus widgets '''
        self.ventana_principal = tk.Frame(self.root, bg=NEGRO)
        self.ventana_principal.pack()

        self.titulo_principal = tk.Label(self.ventana_principal,
                                         text="Recetas de cocina",
                                         fg=BLANCO,
                                         bg=NEGRO,
                                         height=5,
                                         width=20,
                                         font=(FONT, TAMAÑO_FUENTE_TITULO))
        self.titulo_principal.pack(side=tk.TOP)
        self.salir = tk.Button(self.ventana_principal,
                               text="Salir",
                               height=1,
                               width=15,
                               bg=NARANJA,
                               fg=BLANCO,
                               relief="raised",
                               bd=5,
                               activeforeground=BLANCO,
                               activebackground=NARANJA,
                               cursor="hand2",
                               font=(FONT, TAMAÑO_FUENTE_SUBTITULO, "bold"),
                               command=self.salir_aplicacion)
        self.salir.pack(side=tk.BOTTOM, padx=15, pady=15)
        self.agregar = tk.Button(self.ventana_principal,
                                 text="Agregar nueva receta",
                                 height=2,
                                 width=25,
                                 bg=NARANJA,
                                 fg=BLANCO,
                                 relief="raised",
                                 bd=5,
                                 activeforeground=BLANCO,
                                 activebackground=NARANJA,
                                 cursor="hand2",
                                 font=(FONT, TAMAÑO_FUENTE_SUBTITULO, "bold"),
                                 command=lambda: entradaRecetas.crear_ventana_entrada_de_receta(self))
        self.agregar.pack(side=tk.BOTTOM, padx=15, pady=50)
        self.desayunos = tk.Button(self.ventana_principal,
                                   text="Desayunos",
                                   height=3,
                                   width=22,
                                   bg=NARANJA,
                                   fg=BLANCO,
                                   relief="raised",
                                   bd=5,
                                   activeforeground=BLANCO,
                                   activebackground=NARANJA,
                                   cursor="hand2",
                                   font=(FONT, TAMAÑO_FUENTE_SUBTITULO, "bold"),
                                   command=lambda: self.crear_ventana_categoria("Desayunos"))
        self.desayunos.pack(side=tk.LEFT, padx=15, pady=15)
        self.postres = tk.Button(self.ventana_principal,
                                 text="Postres",
                                 height=3,
                                 width=22,
                                 bg=NARANJA,
                                 fg=BLANCO,
                                 relief="raised",
                                 bd=5,
                                 activeforeground=BLANCO,
                                 activebackground=NARANJA,
                                 cursor="hand2",
                                 font=(FONT, TAMAÑO_FUENTE_SUBTITULO, "bold"),
                                 command=lambda: self.crear_ventana_categoria("Postres"))
        self.postres.pack(side=tk.LEFT, padx=15, pady=15)
        self.plato_principal = tk.Button(self.ventana_principal,
                                         text="Plato principal",
                                         height=3,
                                         width=22,
                                         bg=NARANJA,
                                         fg=BLANCO,
                                         relief="raised",
                                         bd=5,
                                         activeforeground=BLANCO,
                                         activebackground=NARANJA,
                                         cursor="hand2",
                                         font=(FONT, TAMAÑO_FUENTE_SUBTITULO, "bold"),
                                         command=lambda: self.crear_ventana_categoria("Plato principal"))
        self.plato_principal.pack(side=tk.LEFT, padx=15, pady=15)

    def crear_ventana_categoria(self, categoria):
        ''' Creacion del treeview con las recetas de cada categoria y
            botones para realizar acciones.'''
        self.ventana_principal.pack_forget()
        self.root.title(categoria)
        self.style = ttk.Style()
        self.style.theme_use("alt")
        self.style.configure("negro.Treeview",
                             background=NEGRO,
                             fieldbackground=NEGRO,
                             foreground=BLANCO,
                             font=TAMAÑO_FUENTE)

        self.recetas_tree = ttk.Treeview(self.root,
                                         columns="col1",
                                         show="headings",
                                         style="negro.Treeview")
        self.recetas_tree.heading("col1", text="Nombre Receta")
        self.botones_frame = tk.LabelFrame(self.root,
                                           text="Botones",
                                           bg=NEGRO,
                                           fg=BLANCO,
                                           font=TAMAÑO_FUENTE)
        self.ver_receta_button = tk.Button(self.botones_frame,
                                           text="Ver Receta",
                                           bg=NARANJA,
                                           fg=BLANCO,
                                           cursor="hand2",
                                           relief="raised",
                                           bd=5,
                                           activeforeground=BLANCO,
                                           activebackground=NARANJA,
                                           font=TAMAÑO_FUENTE,
                                           command=lambda: ManejoDeRecetas.ver_receta(
                                               self,
                                               self.recetas_tree)
                                               )
        self.editar_receta_button = tk.Button(self.botones_frame,
                                              text="Editar Receta",
                                              bg=NARANJA,
                                              fg=BLANCO,
                                              cursor="hand2",
                                              relief="raised",
                                              bd=5,
                                              activeforeground=BLANCO,
                                              activebackground=NARANJA,
                                              font=TAMAÑO_FUENTE,
                                              command=lambda:ManejoDeRecetas.editar_receta(
                                                  self,
                                                  self.recetas_tree)
                                                  )
        self.eliminar_receta_button = tk.Button(self.botones_frame,
                                                text="Eliminar Receta",
                                                bg=NARANJA,
                                                fg=BLANCO,
                                                cursor="hand2",
                                                relief="raised",
                                                bd=5,
                                                activeforeground=BLANCO,
                                                activebackground=NARANJA,
                                                font=TAMAÑO_FUENTE,
                                                command=lambda: ManejoDeRecetas.eliminar_receta(
                                                    self,
                                                    self.recetas_tree))
        self.agregar_receta_button = tk.Button(self.botones_frame,
                                               text="Volver a la pantalla principal",
                                               bg=NARANJA,
                                               fg=BLANCO,
                                               cursor="hand2",
                                               relief="raised",
                                               bd=5,
                                               activeforeground=BLANCO,
                                               activebackground=NARANJA,
                                               font=TAMAÑO_FUENTE,
                                               command=self.mostrar_pantalla_principal)

        self.ver_receta_button.pack(side="left")
        self.editar_receta_button.pack(side="left")
        self.eliminar_receta_button.pack(side="left")
        self.agregar_receta_button.pack(side="left")
        self.botones_frame.pack(side="bottom")
        self.recetas_tree.pack(expand=True, fill='both')

        Almacenamiento.cargar_recetas(self, ARCHIVO_RECETAS)

        for receta in self.diccionario_recetas:
            if receta.get("categoria") == categoria:
                self.recetas_tree.insert('', tk.END, iid=receta['id'], values=(receta.get("nombre"),))

    def salir_aplicacion(self):
        self.root.destroy()
