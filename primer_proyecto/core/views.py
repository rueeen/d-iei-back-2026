from django.shortcuts import render
from .models import Libreria, Libro
# instanciamos libreria
libreria = Libreria()
# Create your views here.
def home(request):
    return render(request, 'core/home.html')

def libro_list(request):
    return render(request, 'core/libro_list.html', context={'libros':libreria.lista_libros})

def formulario_libro(request):
    return render(request, 'core/formulario.html')

def libro_create(request):
    # Sacando info desde request
    isbn:str = request.POST.get('isbn')
    titulo:str = request.POST.get('titulo')
    descripcion:str = request.POST.get('descripcion')
    
    if isbn.strip() == "" or titulo.strip() == "" or descripcion.strip() == "":
        mensaje = "Campos vacios"
        return render(request, 'core/libro_create.html', {'mensaje':mensaje})
    
    # Creando objeto tipo libro
    libro = Libro(isbn, titulo, descripcion)
    # agregando libro a libreria
    mensaje = libreria.agregar_libro(libro)
        
    return render(request, 'core/libro_create.html', mensaje)

# Crear vista para eliminar