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
def libro_delete(request, isbn):
    mensaje = libreria.eliminar_libro(isbn)
    return render(request, 'core/libro_delete.html', mensaje)

def libro_update_form(request, isbn):
    libro = libreria.buscar_libro(isbn)
    if libro is None:
        return render(request, 'core/formulario_actualizar.html', {'error': 'Libro no encontrado'})
    return render(request, 'core/formulario_actualizar.html', {'libro':libro})

def libro_update(request):
    # Sacando info desde request
    isbn:str = request.POST.get('isbn')
    titulo:str = request.POST.get('titulo')
    descripcion:str = request.POST.get('descripcion')
    
    if isbn.strip() == "" or titulo.strip() == "" or descripcion.strip() == "":
        mensaje = "Campos vacios"
        return render(request, 'core/libro_create.html', {'mensaje':mensaje})
    
    libro = Libro(isbn, titulo, descripcion)
    
    mensaje = libreria.actualizar_libro(libro)
    
    return render(request, 'core/libro_update.html', mensaje)