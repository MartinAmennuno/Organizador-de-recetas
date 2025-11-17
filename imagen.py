import tkinter as tk
from almacenamiento import Almacenamiento
from config import *
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import os

class Imagen:
    def crear_ventana_imagen(self):
        self.ventana_procedimiento.pack_forget()
        self.ventana_imagen = tk.Frame(self.root, bg=NEGRO)
        self.ventana_imagen.pack()
        self.botones_ventana_imagen = tk.Frame(self.ventana_imagen, bg=NEGRO)

        self.titulo_ventana_imagen = tk.Label(self.ventana_imagen,
                                              font=(FONT, TAMAÑO_FUENTE_SUBTITULO),
                                              bg=NEGRO,
                                              fg=BLANCO,
                                              text="Ingresa foto para tu receta")
        self.imagen_para_guardar = tk.LabelFrame(self.ventana_imagen,
                                                 bg=NEGRO,
                                                 fg=BLANCO,
                                                 text="Imagen",
                                                 width=500,
                                                 height=500)

        self.boton_imagen = tk.Button(self.imagen_para_guardar,
                                     text="Ingresar imagen",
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
                                     command=lambda: Imagen.ingresar_imagen(
                                         self))
        self.guardar_receta = tk.Button(self.botones_ventana_imagen,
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
        self.salir_pantalla_principal = tk.Button(self.botones_ventana_imagen,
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
        
        self.titulo_ventana_imagen.pack(pady=10)
        self.botones_ventana_imagen.pack(side=tk.BOTTOM)
        self.imagen_para_guardar.pack(side=tk.BOTTOM, pady=10)
        self.boton_imagen.pack(side=tk.LEFT, pady=300, padx=300)
        self.guardar_receta.pack(side=tk.LEFT, pady=15, padx=65)
        self.salir_pantalla_principal.pack(side=tk.LEFT, padx=10)

    def ingresar_imagen(self):
        self.ruta_imagen = filedialog.askopenfilename(
            initialdir="/",
            title="Seleccionar imagen",
            filetypes=(("Archivos de imagen", "*.jpg *.png *.gif"), ("Todos los archivos", "*.*"))
            )
        self.nombre_archivo = os.path.basename(self.ruta_imagen)
        self.ruta_guardado = f"Imagen\\{self.nombre_archivo}"
        
        if os.path.exists(self.ruta_guardado):
            messagebox.showerror("Error", "Esta imagen ya existe para otra receta")
            return
            
        if self.ruta_imagen:
            imagen_pil = Image.open(self.ruta_imagen)
            imagen_pil.thumbnail((THUMBNAIL_VER_RECETA))
            self.imagen_tk = ImageTk.PhotoImage(imagen_pil)

            self.etiqueta_imagen = tk.Label(self.imagen_para_guardar,
                                            image=self.imagen_tk)
            self.boton_imagen.pack_forget()
            self.etiqueta_imagen.pack()

    def cambiar_imagen(self, ventana, ruta_eliminar):
        if getattr(self, "etiqueta_imagen", None):
            self.etiqueta_imagen.pack_forget()

        self.ruta_imagen = filedialog.askopenfilename(
            parent=ventana,
            initialdir="/",
            title="Seleccionar imagen",
            filetypes=(("Archivos de imagen", "*.jpg *.png *.gif"),
                       ("Todos los archivos", "*.*"))
            )
        
        self.nombre_archivo = os.path.basename(self.ruta_imagen)
        self.ruta_guardado = f"Imagen\\{self.nombre_archivo}"
        
        if os.path.exists(self.ruta_guardado):
            messagebox.showerror("Error", "Esta imagen ya existe para otra receta", parent=ventana)
            return
        if ruta_eliminar:
            if os.path.exists(ruta_eliminar):
                os.remove(ruta_eliminar)
                if self.ruta_imagen:
                    imagen_pil = Image.open(self.ruta_imagen)
                    imagen_pil.thumbnail((THUMBNAIL_EDITAR))
                    self.imagen_tk = ImageTk.PhotoImage(imagen_pil)

                    self.etiqueta_imagen = tk.Label(self.imagen_para_guardar,
                                                    image=self.imagen_tk)
                    self.etiqueta_imagen.pack()
        elif ruta_eliminar == None:
            if self.ruta_imagen:
                imagen_pil = Image.open(self.ruta_imagen)
                imagen_pil.thumbnail((THUMBNAIL_EDITAR))
                self.imagen_tk = ImageTk.PhotoImage(imagen_pil)

                self.etiqueta_imagen = tk.Label(self.imagen_para_guardar,
                                                image=self.imagen_tk)

                self.etiqueta_imagen.pack()
