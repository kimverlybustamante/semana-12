# ===============================
# Sistema de Gestión de Biblioteca Digital
# ===============================

class Libro:
    def __init__(self, titulo, autor, categoria, isbn):
        self.datos = (titulo, autor, categoria, isbn)

    @property
    def titulo(self):
        return self.datos[0]

    @property
    def autor(self):
        return self.datos[1]

    @property
    def categoria(self):
        return self.datos[2]

    @property
    def isbn(self):
        return self.datos[3]

    def __str__(self):
        # Representación bonita del libro
        return f"{self.titulo} - {self.autor} ({self.categoria}) [ISBN: {self.isbn}]"


class Usuario:
    def __init__(self, id_usuario, nombre):
        self.id_usuario = id_usuario
        self.nombre = nombre
        self.libros_prestados = []

    def prestar_libro(self, libro):
        self.libros_prestados.append(libro)

    def devolver_libro(self, isbn):
        for libro in self.libros_prestados:
            if libro.isbn == isbn:
                self.libros_prestados.remove(libro)
                return libro
        return None

    def listar_libros_prestados(self):
        if not self.libros_prestados:
            return f"{self.nombre} no tiene libros prestados."
        return [str(libro) for libro in self.libros_prestados]

    def __str__(self):
        # Representación bonita del usuario
        return f"Usuario {self.nombre} (ID: {self.id_usuario})"


class Biblioteca:
    def __init__(self):
        self.libros = {}
        self.usuarios = {}
        self.ids_usuarios = set()

    def añadir_libro(self, libro):
        if libro.isbn in self.libros:
            print(" El libro ya existe en la biblioteca.")
        else:
            self.libros[libro.isbn] = libro
            print(f" Libro añadido: {libro}")

    def quitar_libro(self, isbn):
        if isbn in self.libros:
            eliminado = self.libros.pop(isbn)
            print(f" Libro eliminado: {eliminado}")
        else:
            print(" No se encontró el libro con ese ISBN.")

    def registrar_usuario(self, id_usuario, nombre):
        if id_usuario in self.ids_usuarios:
            print(" El ID ya está registrado.")
        else:
            usuario = Usuario(id_usuario, nombre)
            self.usuarios[id_usuario] = usuario
            self.ids_usuarios.add(id_usuario)
            print(f" Usuario registrado: {usuario}")

    def baja_usuario(self, id_usuario):
        if id_usuario in self.ids_usuarios:
            self.ids_usuarios.remove(id_usuario)
            eliminado = self.usuarios.pop(id_usuario)
            print(f" {eliminado} dado de baja.")
        else:
            print(" Usuario no encontrado.")

    def prestar_libro(self, isbn, id_usuario):
        if isbn not in self.libros:
            print(" Libro no disponible en la biblioteca.")
            return
        if id_usuario not in self.usuarios:
            print(" Usuario no registrado.")
            return

        libro = self.libros.pop(isbn)
        self.usuarios[id_usuario].prestar_libro(libro)
        print(f" Libro prestado: {libro.titulo} → {self.usuarios[id_usuario].nombre}")

    def devolver_libro(self, isbn, id_usuario):
        if id_usuario not in self.usuarios:
            print(" Usuario no registrado.")
            return

        libro = self.usuarios[id_usuario].devolver_libro(isbn)
        if libro:
            self.libros[isbn] = libro
            print(f" Libro devuelto: {libro.titulo}")
        else:
            print(" El usuario no tenía prestado este libro.")

    def buscar_libro(self, texto):
        resultados = []
        for libro in self.libros.values():
            if (texto.lower() in libro.titulo.lower() or
                texto.lower() in libro.autor.lower() or
                texto.lower() in libro.categoria.lower()):
                resultados.append(str(libro))
        return resultados if resultados else [" No se encontraron resultados."]

    def listar_libros_prestados(self, id_usuario):
        if id_usuario not in self.usuarios:
            return " Usuario no encontrado."
        return self.usuarios[id_usuario].listar_libros_prestados()


# ===============================
# PRUEBA DEL SISTEMA
# ===============================
if __name__ == "__main__":
    biblio = Biblioteca()

    # Crear libros
    libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", "Novela", "1234")
    libro2 = Libro("El Quijote", "Miguel de Cervantes", "Clásico", "5678")

    # Añadir libros
    biblio.añadir_libro(libro1)
    biblio.añadir_libro(libro2)

    # Registrar usuarios (Kimverly y James)
    biblio.registrar_usuario(1, "Kimverly")
    biblio.registrar_usuario(2, "James")

    # Prestar libro a Kimverly
    biblio.prestar_libro("1234", 1)

    # Buscar libro
    print(biblio.buscar_libro("Quijote"))

    # Listar libros prestados por Kimverly
    print(biblio.listar_libros_prestados(1))

    # Devolver libro
    biblio.devolver_libro("1234", 1)

    # Dar de baja a James
    biblio.baja_usuario(2)