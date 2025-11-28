from django.shortcuts import render, get_object_or_404
from .models import Diseno, Coleccion
# Create your views here.
def index(request):
    # 1. Obtener todos los diseños disponibles.
    #    Ordena por fecha de creación descendente para mostrar los más nuevos primero.
    todos_disenos_disponibles = Diseno.objects.filter(
        disponible=True
    ).prefetch_related(
        # Mantiene la precarga de imágenes para eficiencia en el template
        'imagenes' 
    ).order_by('-fecha_creacion')
    
    # 2. Preparar el diccionario de contexto.
    context = {
        # Ahora el template recibirá una lista simple de diseños.
        'disenos': todos_disenos_disponibles,
    }

    # 3. Renderizar el template, pasando el contexto.
    return render(request, 'index.html', context)

def disenos(request):
    """
    Obtiene todas las colecciones que tienen diseños disponibles
    y precarga esos diseños para el template.
    """
    # 1. Consulta optimizada: Obtiene colecciones y precarga sus diseños disponibles.
    colecciones_con_disenos = Coleccion.objects.filter(
        disenos__disponible=True # Filtra solo colecciones que tienen diseños disponibles
    ).prefetch_related(
        # Precarga los diseños relacionados para evitar consultas N+1
        'disenos'
    ).order_by('nombre').distinct()
    
    context = {
        'colecciones': colecciones_con_disenos,
    }

    # Asume que el template para esta página es 'disenos.html'
    return render(request, 'diseños.html', context)

def administrador(request):
    return render(request, 'administrador.html')

def detalle_diseno(request, diseno_id):
    """
    Muestra la página de detalles de un diseño específico.
    """
    # 1. Obtener el objeto Diseno por su ID.
    #    Si el objeto no existe, Django devuelve automáticamente una página 404.
    diseno = get_object_or_404(
        Diseno.objects.prefetch_related('imagenes'),
        pk=diseno_id
    )

    # 2. Obtener el resto de diseños de la misma colección para la sección "Relacionados".
    #    Excluimos el diseño actual (pk!=diseno_id)
    disenos_relacionados = Diseno.objects.filter(
        coleccion=diseno.coleccion,
        disponible=True
    ).exclude(
        pk=diseno_id
    )[:4] # Limitamos a 4 diseños relacionados

    # 3. Preparar el diccionario de contexto.
    context = {
        'diseno': diseno,
        'relacionados': disenos_relacionados,
    }

    # 4. Renderizar el template correcto.
    return render(request, 'detalle_diseno.html', context)
