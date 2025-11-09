from typing import List, Optional, Dict
from decimal import Decimal
from models.models import Producto, Categoria, TipoCategoria
from repositories.interfaces import IProductoRepository, ICategoriaRepository

"""
SERVICIO DE APLICACIÓN - LÓGICA DE NEGOCIO
==========================================

Este archivo demuestra cómo la LÓGICA DE NEGOCIO debe estar separada
de la LÓGICA DE ACCESO A DATOS (repositorios).

PATRÓN REPOSITORIO EN ACCIÓN - SERVICIO:
=======================================
MenuService es el CONSUMIDOR de los repositorios y demuestra:

1. INVERSIÓN DE DEPENDENCIAS:
   - Depende de interfaces (IProductoRepository) NO de implementaciones concretas
   - Recibe repositorios por inyección de dependencias en constructor

2. LÓGICA DE NEGOCIO PURA:
   - Combina datos de múltiples repositorios
   - Implementa reglas de negocio (ej: solo productos disponibles)
   - Procesa y transforma datos para casos de uso específicos

3. ABSTRACCIÓN DE PERSISTENCIA:
   - NO sabe ni le importa dónde están los datos (memoria, archivo, BD)
   - Usa operaciones abstractas definidas en interfaces
   - Puede funcionar con CUALQUIER implementación de repositorio

EN PRODUCCIÓN REAL:
==================
Los servicios como este contendrían:
- Validaciones de negocio más complejas
- Transacciones que afecten múltiples repositorios
- Lógica de autorización y seguridad  
- Integración con servicios externos
- Manejo de eventos de dominio
- Cache de aplicación
"""

class MenuService:
    """
    Servicio que maneja la lógica de negocio del men�� de la cafetería
    
    DEMOSTRACIÓN DEL PATRÓN REPOSITORIO - CONSUMIDOR:
    ================================================
    Este servicio es el ejemplo perfecto de cómo usar repositorios correctamente:
    
    1. INYECCIÓN DE DEPENDENCIAS:
       - Recibe repositorios como parámetros en constructor
       - Trabaja SOLO con interfaces, nunca con implementaciones concretas
       
    2. LÓGICA DE NEGOCIO CONCENTRADA:
       - Combina datos de múltiples fuentes (productos + categorías)
       - Aplica reglas de negocio (solo productos disponibles)
       - Procesa datos para casos de uso específicos
       
    3. INDEPENDENCIA DE PERSISTENCIA:
       - No sabe si los datos vienen de memoria, archivos, BD, API, etc.
       - Puede funcionar con CUALQUIER implementación de repositorio
       - Testing fácil: Se pueden inyectar repositorios mock
    """
    
    def __init__(self, producto_repo: IProductoRepository, categoria_repo: ICategoriaRepository):
        """
        Constructor que demuestra INYECCIÓN DE DEPENDENCIAS
        
        PATRÓN REPOSITORIO - PRINCIPIO CLAVE:
        ====================================
        El servicio RECIBE los repositorios, no los crea.
        Esto permite:
        - Testing: inyectar mocks en lugar de repositorios reales
        - Flexibilidad: cambiar implementaciones sin modificar el servicio  
        - Configuración: diferentes repositorios para diferentes entornos
        
        EN PRODUCCIÓN REAL:
        ==================
        Esto se manejaría con un Dependency Injection Container:
        
        # FastAPI example:
        def create_menu_service(
            producto_repo: IProductoRepository = Depends(get_producto_repo),
            categoria_repo: ICategoriaRepository = Depends(get_categoria_repo)
        ) -> MenuService:
            return MenuService(producto_repo, categoria_repo)
        """
        self._producto_repo = producto_repo
        self._categoria_repo = categoria_repo
    
    def obtener_menu_completo(self) -> Dict[str, List[Producto]]:
        """Obtiene el menú completo organizado por categorías"""
        categorias = self._categoria_repo.obtener_activas()
        productos = self._producto_repo.obtener_disponibles()
        
        menu = {}
        for categoria in categorias:
            productos_categoria = [p for p in productos if p.categoria_id == categoria.id]
            if productos_categoria:  # Solo incluir categorías que tienen productos
                menu[categoria.nombre] = productos_categoria
        
        return menu
    
    def buscar_productos(self, termino: str) -> List[Producto]:
        """Busca productos por nombre"""
        return self._producto_repo.buscar_por_nombre(termino)
    
    def obtener_productos_por_categoria(self, categoria_id: int) -> List[Producto]:
        """Obtiene todos los productos disponibles de una categoría"""
        productos = self._producto_repo.obtener_por_categoria(categoria_id)
        return [p for p in productos if p.disponible]
    
    def obtener_productos_por_tipo_categoria(self, tipo: TipoCategoria) -> List[Producto]:
        """Obtiene productos por tipo de categoría"""
        categorias = self._categoria_repo.obtener_por_tipo(tipo)
        productos = []
        
        for categoria in categorias:
            if categoria.activa:
                productos_categoria = self.obtener_productos_por_categoria(categoria.id)
                productos.extend(productos_categoria)
        
        return productos
    
    def obtener_producto_detalle(self, producto_id: int) -> Optional[Dict]:
        """Obtiene los detalles completos de un producto incluyendo su categoría"""
        producto = self._producto_repo.obtener_por_id(producto_id)
        if not producto:
            return None
        
        categoria = self._categoria_repo.obtener_por_id(producto.categoria_id)
        
        return {
            'producto': producto,
            'categoria': categoria,
            'ingredientes': producto.ingredientes,
            'informacion_nutricional': {
                'calorias': producto.calorias or 'No disponible'
            }
        }
    
    def filtrar_productos_por_precio(self, precio_min: Decimal = None, precio_max: Decimal = None) -> List[Producto]:
        """Filtra productos por rango de precio"""
        productos = self._producto_repo.obtener_disponibles()
        
        if precio_min is not None:
            productos = [p for p in productos if p.precio >= precio_min]
        
        if precio_max is not None:
            productos = [p for p in productos if p.precio <= precio_max]
        
        return productos
    
    def obtener_productos_por_calorias(self, max_calorias: int) -> List[Producto]:
        """Obtiene productos con un máximo de calorías"""
        productos = self._producto_repo.obtener_disponibles()
        return [p for p in productos if p.calorias and p.calorias <= max_calorias]
    
    def obtener_estadisticas_menu(self) -> Dict:
        """Obtiene estadísticas del menú"""
        productos = self._producto_repo.obtener_todos()
        productos_disponibles = self._producto_repo.obtener_disponibles()
        categorias = self._categoria_repo.obtener_todas()
        categorias_activas = self._categoria_repo.obtener_activas()
        
        # Calcular precio promedio
        precios = [p.precio for p in productos_disponibles]
        precio_promedio = sum(precios) / len(precios) if precios else 0
        
        # Encontrar producto más caro y más barato
        producto_mas_caro = max(productos_disponibles, key=lambda p: p.precio) if productos_disponibles else None
        producto_mas_barato = min(productos_disponibles, key=lambda p: p.precio) if productos_disponibles else None
        
        # Contar productos por categoría
        productos_por_categoria = {}
        for categoria in categorias_activas:
            count = len(self.obtener_productos_por_categoria(categoria.id))
            if count > 0:
                productos_por_categoria[categoria.nombre] = count
        
        return {
            'total_productos': len(productos),
            'productos_disponibles': len(productos_disponibles),
            'total_categorias': len(categorias),
            'categorias_activas': len(categorias_activas),
            'precio_promedio': precio_promedio,
            'producto_mas_caro': producto_mas_caro,
            'producto_mas_barato': producto_mas_barato,
            'productos_por_categoria': productos_por_categoria
        }
    
    def obtener_todas_las_categorias(self) -> List[Categoria]:
        """Obtiene todas las categorías activas"""
        return self._categoria_repo.obtener_activas()
    
    def recomendar_productos_similares(self, producto_id: int, limite: int = 3) -> List[Producto]:
        """Recomienda productos similares basados en la categoría"""
        producto = self._producto_repo.obtener_por_id(producto_id)
        if not producto:
            return []
        
        # Obtener productos de la misma categoría
        productos_similares = self.obtener_productos_por_categoria(producto.categoria_id)
        
        # Excluir el producto actual y limitar resultados
        productos_similares = [p for p in productos_similares if p.id != producto_id]
        
        return productos_similares[:limite]