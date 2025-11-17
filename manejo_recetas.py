import json
import tkinter as tk
from config import *
import os
from PIL import Image, ImageTk
from almacenamiento import Almacenamiento
from imagen import Imagen
from tkinter import ttk, messagebox


class ManejoDeRecetas:
    def ver_receta(self, recetas_tree):
        ''' Funcion que selecciona una receta y muestra su contenido '''
        if not recetas_tree.selection():
            messagebox.showerror("Error", "No se ha seleccionado ninguna receta")
            return

        self.seleccion = recetas_tree.selection()[0]
        self.id_receta = str(self.seleccion)

        Almacenamiento.cargar_recetas(self, ARCHIVO_RECETAS)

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

        nombre = None
        for receta in self.diccionario_recetas:
            if receta["id"] == self.id_receta:
                nombre = receta["nombre"]
                categoria = receta["categoria"]
                ingredientes = receta["ingredientes"]
                procedimientos = receta["procedimientos"]

                if "imagen" in receta:
                    imagen = receta["imagen"]
                    try:
                        self.img = Image.open(imagen)
                        self.img.thumbnail(THUMBNAIL_VER_RECETA)
                        self.imagen_tk = ImageTk.PhotoImage(self.img)
                        imagen_receta = tk.Label(frame_receta,
                                image=self.imagen_tk)
                        imagen_receta.config(bg=NEGRO, fg=BLANCO)
                        imagen_receta.pack(side=tk.RIGHT, padx=15, pady=10)
                    except FileNotFoundError:
                        messagebox.showerror("Error", f"Imagen no encontrada: {imagen}")
                        return
                    except Exception:
                        pass
                break
        
        if not nombre:
            messagebox.showerror("Error", "Receta no encontrada")
            return

        titulo_contenido_receta = tk.Label(frame_receta,
                                           font=(FONT, TAMAÑO_FUENTE_SUBTITULO+10),
                                           text=nombre)
        titulo_contenido_receta.config(bg=NEGRO, fg=BLANCO)
        categoria_receta = tk.Label(frame_receta,
                                    font=(FONT, TAMAÑO_FUENTE),
                                    text="Categoria: " + categoria)
        categoria_receta.config(bg=NEGRO, fg=BLANCO)

        contenido_receta = tk.Label(frame_receta,
                                    font=(FONT, TAMAÑO_FUENTE),
                                    text=" \n\nIngredientes: \n\n• "+"\n• " .join(
                                        ingredientes) + " \n\nProcedimiento: \n\n" +  procedimientos,
                                          wraplength=450)
        
        contenido_receta.config(bg=NEGRO, fg=BLANCO)
        titulo_contenido_receta.pack(pady=10)
        categoria_receta.pack(pady=10)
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
            self.id_receta = str(self.seleccion)

            Almacenamiento.cargar_recetas(self, ARCHIVO_RECETAS)

            for receta in self.diccionario_recetas:
                if receta["id"] == self.id_receta:
                    recetas_tree.delete(self.seleccion)
                    if "imagen" in receta:
                        ruta_eliminar = receta["imagen"]
                        if os.path.exists(ruta_eliminar):
                            os.remove(ruta_eliminar)
                        del receta["imagen"]
                        nueva_lista = [d for d in self.diccionario_recetas if d.get("id") != self.id_receta]
                        with open(ARCHIVO_RECETAS, "w") as f:
                            json.dump(nueva_lista, f, indent=4)
                    else:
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

        self.seleccion = recetas_tree.selection()[0]
        self.id_receta = str(self.seleccion)

        Almacenamiento.cargar_recetas(self, ARCHIVO_RECETAS)
        self.imagen = None

        for receta in self.diccionario_recetas:
            if receta["id"] == self.id_receta:
                if "imagen" in receta:
                    nombre = receta["nombre"]
                    categoria = receta["categoria"]
                    self.lista_ingredientes = receta["ingredientes"]
                    self.procedimientos = receta["procedimientos"]
                    self.imagen = receta["imagen"]

                else:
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
        self.opciones_categorias = CATEGORIAS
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
                                           command=lambda: ManejoDeRecetas.editar_procedimiento_imagen(
                                                    self,
                                                    self.procedimientos,
                                                    self.imagen))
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

    def editar_procedimiento_imagen(self, procedimientos, imagen_guardada):
        self.columna_izquierda.grid_forget()
        self.columna_derecha.grid_forget()

        # Editar procedimiento
        self.ventana_editar.columnconfigure(0, weight=1)
        self.ventana_editar.columnconfigure(1, weight=1)
        self.frame_procedimiento = tk.Frame(self.ventana_editar, bg=NEGRO)
        self.frame_imagen = tk.Frame(self.ventana_editar, bg=NEGRO)
        self.frame_procedimiento.place(x=0, y=0, width=490, height=780)
        self.frame_imagen.place(x=520, y=0, width=490, height=780)

        self.ingresa_procedimiento = tk.Label(self.frame_procedimiento,
                                              text="Procedimiento",
                                              bg=NEGRO,
                                              fg=BLANCO,
                                              height=2,
                                              width=14,
                                              font=(FONT, TAMAÑO_FUENTE_SUBTITULO))
        self.ingresa_imagen = tk.Label(self.frame_imagen,
                                              text="Imagen",
                                              bg=NEGRO,
                                              fg=BLANCO,
                                              height=2,
                                              width=14,
                                              font=(FONT, TAMAÑO_FUENTE_SUBTITULO))
        self.procedimiento = tk.Text(self.frame_procedimiento,
                                     wrap=tk.WORD,
                                     height=25,
                                     width=53,
                                     font=(TAMAÑO_FUENTE_BOTONES))
        self.procedimiento.insert(tk.END, procedimientos)
        self.ingresa_procedimiento.place(x=170, y=5, width=200, height=50)
        self.procedimiento.place(x=50, y=70, width=450, height=600)
        self.ingresa_imagen.place(x=130, y=5, width=200, height=50)

        self.guardar_receta = tk.Button(self.frame_procedimiento,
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
        
        # Comprobar si se a guardado una imagen y visualizarla
        if imagen_guardada:
            self.img = Image.open(imagen_guardada)
            self.img.thumbnail(THUMBNAIL_VER_RECETA)
            self.imagen_tk = ImageTk.PhotoImage(self.img)
            self.imagen_para_guardar = tk.Label(self.frame_imagen,
                                                    bg=NEGRO,
                                                    fg=BLANCO,
                                                    image=self.imagen_tk)

            self.boton_imagen = tk.Button(self.frame_imagen,
                                        text="Cambiar imagen",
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
                                        command=lambda: Imagen.cambiar_imagen(
                                            self,
                                            self.ventana_editar,
                                            imagen_guardada))
        
            self.guardar_receta.place(x=170, y=700, width=200, height=50 )
            self.imagen_para_guardar.place(x=20, y=50, width=400, height=400 )
            self.boton_imagen.place(x=130, y=470, width=200, height=50 )

        elif imagen_guardada == None:
            self.imagen_para_guardar = tk.Label(self.frame_imagen,
                                                    bg=NEGRO,
                                                    fg=BLANCO)

            self.boton_imagen = tk.Button(self.frame_imagen,
                                        text="Agregar imagen",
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
                                        command=lambda: Imagen.cambiar_imagen(
                                            self,
                                            self.ventana_editar,
                                            imagen_guardada))
            self.guardar_receta.place(x=170, y=700, width=200, height=50 )
            self.imagen_para_guardar.place(x=20, y=50, width=400, height=400 )
            self.boton_imagen.place(x=130, y=470, width=200, height=50 )       

    def agregar_nuevo_ingrediente(self):
        self.row_n = len(self.total_ingredientes)+4
        self.ingredientes = tk.Entry(self.frame_ingredientes, width=35, font=(TAMAÑO_FUENTE_BOTONES))
        self.ingredientes.grid(row=self.row_n+1, column=1, pady=5)
        self.total_ingredientes.append(self.ingredientes)

    def eliminar_ingredientes(self):
        if self.total_ingredientes:
            self.ultimo_ingrediente = self.total_ingredientes.pop()
            self.ultimo_ingrediente.destroy()
