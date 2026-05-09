class ____:
    # def __init__....:
    def __init__(self, titulo, autor, paginas):

        self.titulo = titulo,
        self.autor = autor,
        self.paginas = paginas, 
        self.disponible = True
    
    # def prestar...
    def prestar(self):
        if self.disponible: 
            self.disponible = False
            return f'El libro "{self.titulo}" ha sido prestado. '
        else: 
            return f'El libro "{self.titulo}" no esta disponible. '
     
    
    # def devolver...
    def devolver(self):
        if not self.disponible:
            self.disponible = True
            return f'El libro "{self.titulo}" ha sido devuelto. '
        else:
             return f'El libro "{self.titulo}" ya estaba en la biblioteca. '
            
    
    # def informacion...
    def informacion(self):
        estado = "Disponible" if self.disponible else "Prestado"

        return (
             f"Titulo: {self.titulo}\n"
            f"Autor: {self.autor}\n"
            f"Paginas: {self.paginas}\n"
            f"Estado: {estado}"
        )


# Prueba de la clase Libro
def main():
    # Crear dos objetos libro diferentes
    libro1 = ____("Don Quijote de la Mancha", "Miguel de Cervantes", 863)
    libro2 = ____("Cien años de soledad", "Gabriel Garcia Marquez", 471)
    
    # Mostrar información inicial de los libros
    print("=== Información inicial de los libros ===")
    print(libro1.informacion())
    print("\n")
    print(libro2.informacion())
    print("\n")
    
    # Prestar los libros
    print("=== Prestamo de libros ===")
    print(libro1.prestar())
    print(libro2.prestar())
    print("\n")
    
    # Intentar prestar un libro ya prestado
    print("=== Intento de prestamo de libros ya prestados ===")
    print(libro1.prestar())
    print("\n")
    
    # Mostrar información después del préstamo
    print("=== Informacion después del prestamo ===")
    print(libro1.informacion())
    print("\n")
    
    # Devolver un libro
    print("=== Devolucion de libros ===")
    print(libro1.devolver())
    print("\n")
    
    # Intentar devolver un libro ya disponible
    print("=== Intento de devolucion de libros ya disponibles ===")
    print(libro1.devolver())
    print("\n")
    
    # Mostrar información final
    print("=== Informacion final de los libros ===")
    print(libro1.informacion())
    print("\n")
    print(libro2.informacion())


if __name__ == "__main__":
    main()