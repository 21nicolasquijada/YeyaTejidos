from django.contrib import admin
from .models import Coleccion, Diseno, ImagenDiseno
# Register your models here.

class ImagenDisenoInline(admin.StackedInline):
    # Usa admin.TabularInline para un diseño más compacto (una sola fila por imagen)
    # o admin.StackedInline para un diseño más amplio (más legible para la usuaria).
    model = ImagenDiseno
    extra = 1  # Permite subir al menos 1 imagen adicional por defecto
    fields = ('imagen', 'es_principal',) # Campos visibles en el inline
    
    # OPCIONAL: Si deseas mostrar una miniatura de la imagen existente.
    # readonly_fields = ('miniatura',) 
    # def miniatura(self, obj):
    #     if obj.imagen:
    #         return format_html('<img src="{}" width="100" />'.format(obj.imagen.url))
    #     return "No Image"


# 2. REGISTRO DEL MODELO DISENO
@admin.register(Diseno)
class DisenoAdmin(admin.ModelAdmin):
    # Campos que se muestran en la lista de Diseños
    list_display = ('nombre', 'coleccion', 'precio', 'disponible', 'fecha_creacion',)
    
    # Filtros laterales
    list_filter = ('coleccion', 'disponible',)
    
    # Campos de búsqueda
    search_fields = ('nombre', 'descripcion_corta',)
    
    # Campo que usa el Inline: Esto integra el formulario de ImagenDiseno
    inlines = [ImagenDisenoInline]
    
    # Organización de los campos en el formulario de edición (para simplificar la vista)
    fieldsets = (
        ('Información Principal', {
            'fields': ('nombre', 'coleccion', 'precio', 'disponible')
        }),
        ('Descripciones y Detalles', {
            'fields': ('descripcion_corta', 'descripcion_larga')
        }),
        ('Fechas (Gestión Interna)', {
            'fields': ('fecha_creacion',),
            'classes': ('collapse',), # Oculta esta sección por defecto para simplificar
        }),
    )


# 3. REGISTRO DEL MODELO COLECCIÓN
@admin.register(Coleccion)
class ColeccionAdmin(admin.ModelAdmin):
    # Campos que se muestran en la lista de Colecciones
    list_display = ('nombre',)
    search_fields = ('nombre',)