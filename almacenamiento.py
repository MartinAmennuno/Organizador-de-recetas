import json
import uuid
import os
import shutil
from config import *
from tkinter import messagebox


class Almacenamiento:
    def cargar_recetas(self, ruta):
        try:
            with open(ruta, "r", encoding="utf-8") as f:
                self.diccionario_recetas = json.load(f)
                return self.diccionario_recetas
        except FileNotFoundError:
            return []
        except json.JSONDecodeError:
            return []

    def guardar_recetas(self, ruta, nombre_guardado, categoria_guardada):
        if nombre_guardado == "":
            messagebox.showerror("Error", "Receta sin nombre")
            return
        elif categoria_guardada == "Elije una categoria":
            messagebox.showerror("Error", "Receta sin categoria")
            return

        else:
            try:
                with open(ruta, "w", encoding="utf-8") as f:
                    json.dump(self.diccionario_recetas, f, ensure_ascii=False, indent=4)

                    messagebox.showinfo("Receta",
                                        "Receta guardada correctamente.")
            except PermissionError:
                messagebox.showerror("Error",
                                     f"No tienes permisos para escribir en el archivo '{ruta}'.")
            except FileNotFoundError:
                messagebox.showerror("Error",
                                     f"La ruta especificada para el archivo '{ruta}' no existe.")

    def guardar_datos(self, total_ingredientes, nombre, menu_opciones_categorias, procedimiento):
        ''' Funcion que obtiene los datos del usuario, los agrega a un
            diccionario y los guarda en un archivo JSON.'''
        self.total_ingredientes_editados = []
        for self.ingredientes in total_ingredientes:
            self.total_ingredientes_editados.append(self.ingredientes.get())
        self.nombre_guardado = nombre.get()
        self.categoria_guardada = menu_opciones_categorias.get()
        self.procedimiento_guardado = procedimiento.get("1.0", "end-1c")
        self.new_uuid = uuid.uuid4()
        self.uuid_string = str(self.new_uuid)

        # Comprobar si el usuario ingreso una imagen.
        if getattr(self, "ruta_imagen", None):
            self.destino_archivo = IMAGEN_DIR
            if not os.path.exists(self.destino_archivo):
                os.makedirs(self.destino_archivo)

            shutil.copy(self.ruta_imagen, self.destino_archivo)
            self.nombre_archivo = os.path.basename(self.ruta_imagen)
            self.imagen_guardada = f"{self.destino_archivo}{self.nombre_archivo}"

            nueva_receta = {
                "id": self.uuid_string,
                "nombre": self.nombre_guardado,
                "categoria": self.categoria_guardada,
                "ingredientes": self.total_ingredientes_editados,
                "procedimientos": self.procedimiento_guardado,
                "imagen":self.imagen_guardada
            }
        else:
            nueva_receta = {
                "id": self.uuid_string,
                "nombre": self.nombre_guardado,
                "categoria": self.categoria_guardada,
                "ingredientes": self.total_ingredientes_editados,
                "procedimientos": self.procedimiento_guardado
            }

        Almacenamiento.cargar_recetas(self, ARCHIVO_RECETAS)
        self.diccionario_recetas.append(nueva_receta)
        Almacenamiento.guardar_recetas(self, ARCHIVO_RECETAS, self.nombre_guardado, self.categoria_guardada)
        self.mostrar_pantalla_principal()

    def guardar_datos_editados(self, recetas_tree, total_ingredientes, nombre, menu_opciones_categorias, procedimiento):
        ''' Funcion que sobreescribe la receta guardada con
            la receta editada. '''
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

        self.total_ingredientes_editados = []
        for self.ingredientes in total_ingredientes:
            self.total_ingredientes_editados.append(self.ingredientes.get())
        self.nombre_guardado = nombre.get()
        self.categoria_guardada = menu_opciones_categorias.get()
        self.procedimiento_guardado = procedimiento.get("1.0", "end-1c")

        if getattr(self, "ruta_imagen", None):
            self.destino_archivo = IMAGEN_DIR
            if not os.path.exists(self.destino_archivo):
                os.makedirs(self.destino_archivo)

            shutil.copy(self.ruta_imagen, self.destino_archivo)
            self.nombre_archivo = os.path.basename(self.ruta_imagen)
            self.imagen_guardada = f"{self.destino_archivo}{self.nombre_archivo}"

            nueva_receta = {
                "id": self.id_receta,
                "nombre": self.nombre_guardado,
                "categoria": self.categoria_guardada,
                "ingredientes": self.total_ingredientes_editados,
                "procedimientos": self.procedimiento_guardado,
                "imagen":self.imagen_guardada
            }
        else:
            nueva_receta = {
                "id": self.id_receta,
                "nombre": self.nombre_guardado,
                "categoria": self.categoria_guardada,
                "ingredientes": self.total_ingredientes_editados,
                "procedimientos": self.procedimiento_guardado
            }

        Almacenamiento.cargar_recetas(self, ARCHIVO_RECETAS)
        self.diccionario_recetas.append(nueva_receta)
        Almacenamiento.guardar_recetas(self, ARCHIVO_RECETAS, self.nombre_guardado, self.categoria_guardada)

        self.mostrar_pantalla_principal()
