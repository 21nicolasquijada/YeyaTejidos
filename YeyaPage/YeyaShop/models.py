from django.db import models

# Importar funciones necesarias para la lógica
from django.utils import timezone 
from datetime import timedelta 

# --- MODELO 1: COLECCION (CATEGORÍA) ---
class Coleccion(models.Model):
    """
    Define las categorías principales de los tejidos (Ej: Gorros y Boinas).
    Solo contiene el nombre para ser simple y seleccionable.
    """
    nombre = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="Nombre de la Colección"
    )

    class Meta:
        verbose_name = "Colección"
        verbose_name_plural = "Colecciones"
        
    def __str__(self):
        return self.nombre


# --- MODELO 2: DISENO (PRODUCTO PRINCIPAL) ---
class Diseno(models.Model):
    """
    Almacena la información principal de cada diseño de tejido.
    """
    coleccion = models.ForeignKey(
        Coleccion,
        on_delete=models.CASCADE,
        related_name='disenos',
        verbose_name="Colección Principal"
    )
    
    nombre = models.CharField(
        max_length=200,
        verbose_name="Nombre del Diseño"
    )
    
    precio = models.IntegerField(
        verbose_name="Precio de Venta (Valor Entero)",
        help_text="Solo números enteros. No se admiten decimales."
    )
    
    descripcion_corta = models.TextField(
        verbose_name="Descripción Breve",
        help_text="Texto que se mostrará en el listado de la tienda.",
        max_length=255
    )
    
    descripcion_larga = models.TextField(
        verbose_name="Descripción Detallada",
        help_text="Materiales, cuidados y técnica de tejido."
    )
    
    fecha_creacion = models.DateTimeField(
        default=timezone.now,
        verbose_name="Fecha de Creación"
    )
    
    disponible = models.BooleanField(
        default=True,
        verbose_name="Disponible en Tienda",
        help_text="Marcar para mostrar el diseño en la web."
    )

    class Meta:
        verbose_name = "Diseño de Tejido"
        verbose_name_plural = "Diseños de Tejidos"
        ordering = ['-fecha_creacion'] # Los más nuevos primero

    def __str__(self):
        return self.nombre
    
    def imagen_principal(self):
        """Busca y devuelve la primera imagen marcada como principal. 
           Ideal para usar en listados y evitar TemplateSyntaxError."""
        # Se filtra usando el related_name 'imagenes'
        return self.imagenes.filter(es_principal=True).first()
    
    # LÓGICA INTEGRADA: Propiedad para manejar si un diseño es "Nuevo"
    @property
    def es_nuevo(self):
        """Devuelve True si el diseño se creó en los últimos 30 días."""
        return self.fecha_creacion >= (timezone.now() - timedelta(days=30))


# --- MODELO 3: IMAGENES DEL DISEÑO (GALERÍA) ---
class ImagenDiseno(models.Model):
    """
    Permite subir múltiples imágenes para un solo diseño.
    """
    diseno = models.ForeignKey(
        Diseno,
        on_delete=models.CASCADE,
        related_name='imagenes',
        verbose_name="Diseño Asociado"
    )
    
    imagen = models.ImageField(
        upload_to='disenos_fotos/',  # Directorio donde se guardarán las imágenes
        verbose_name="Archivo de Imagen"
    )
    
    es_principal = models.BooleanField(
        default=False,
        verbose_name="Imagen Principal",
        help_text="Marcar si esta es la miniatura del diseño."
    )

    class Meta:
        verbose_name = "Imagen de Diseño"
        verbose_name_plural = "Imágenes de Diseños"
        # Muestra la imagen principal primero, luego las demás.
        ordering = ['-es_principal', 'id'] 

    def __str__(self):
        return f"Imagen para {self.diseno.nombre} (Principal: {self.es_principal})"