from django.db import models

# Create your models here.
class Libro:
    def __init__(self, isbn, titulo, descripcion):
        self.isbn = isbn
        self.titulo = titulo
        self.descripcion = descripcion
        
class Libreria:
    def __init__(self):
        l1 = Libro('111', 'El señor de los anillos', 'Libro de fantasia y aventura')
        l2 = Libro('222', 'La llamada de Cthulhu', 'Libro de terror y cosmos')
        l3 = Libro('333', 'El psicoanalista', 'Libro de drama y aventura')
        
        self.lista_libros = [l1, l2, l3]
        
    def agregar_libro(self, libro:Libro):
        if self.buscar_libro(libro.isbn):
            return {'mensaje': 'ISBN ya registrado'}
        
        self.lista_libros.append(libro)
        return {'mensaje': 'Libro agregado'}
    
    def buscar_libro(self, isbn:str):
        for libro in self.lista_libros:
            if libro.isbn == isbn:
                return libro
        return None
    