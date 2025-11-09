from typing import List, Optional
from decimal import Decimal
from models.models import Producto, Categoria, TipoCategoria, TamanoProducto
from repositories.interfaces import IProductoRepository, ICategoriaRepository

"""
IMPLEMENTACIÓN CONCRETA DEL PATRÓN REPOSITORIO - EN MEMORIA
==========================================================

Este archivo demuestra una implementación CONCRETA del patrón repositorio
que almacena datos en memoria (RAM).

CUÁNDO USAR REPOSITORIOS EN MEMORIA:
===================================
✅ IDEAL PARA:
- Testing unitario (datos predecibles y aislados)
- Desarrollo y prototipado rápido
- Datos temporales o de sesión
- Cache de aplicación
- Entornos donde no se requiere persistencia

❌ NO USAR PARA:  
- Datos que deben persistir entre ejecuciones
- Aplicaciones con múltiples instancias
- Datos críticos de negocio
- Volúmenes grandes de información

EN PRODUCCIÓN REAL:
==================
Los repositorios en memoria se usan típicamente para:
- Unit Testing: Datos controlados sin dependencias externas
- Caching Layer: Redis o Memcached implementarían esta interfaz
- Session Storage: Datos temporales del usuario
- Feature Flags: Configuración que cambia dinámicamente
"""

class ProductoMemoryRepository(IProductoRepository):
    """
    Implementación del repositorio de productos que almacena datos en memoria
    
    PATRÓN REPOSITORIO - IMPLEMENTACIÓN CONCRETA #1:
    ===============================================
    Esta clase es una implementación CONCRETA de IProductoRepository.
    Demuestra cómo diferentes tecnologías pueden implementar la misma interfaz.
    
    CARACTERÍSTICAS DE ESTA IMPLEMENTACIÓN:
    ======================================
    - Almacenamiento: Lista Python en memoria (RAM)
    - Persistencia: NO - datos se pierden al cerrar aplicación  
    - Performance: EXCELENTE - acceso directo a memoria
    - Concurrencia: NO thread-safe por defecto
    - Escalabilidad: LIMITADA - memoria de una sola máquina
    
    COMPARACIÓN CON OTRAS IMPLEMENTACIONES:
    ======================================
    - vs FileRepository: Más rápido, menos persistente
    - vs DatabaseRepository: Más simple, menos robusto
    - vs APIRepository: Sin latencia de red, sin datos remotos
    - vs CacheRepository: Similar uso, diferente tecnología subyacente
    """
    
    def __init__(self):
        self._productos: List[Producto] = []
        self._siguiente_id = 1
        self._cargar_datos_iniciales()
    
    def _cargar_datos_iniciales(self):
        """Carga algunos productos iniciales para demostración"""
        productos_iniciales = [
            Producto(1, "Café Americano", "Café negro clásico", Decimal("2.50"), 1, True, TamanoProducto.MEDIANO, ["Café", "Agua"], 5),
            Producto(2, "Cappuccino", "Café con leche espumosa", Decimal("3.50"), 1, True, TamanoProducto.GRANDE, ["Café", "Leche", "Espuma"], 120),
            Producto(3, "Latte", "Café con mucha leche", Decimal("4.00"), 1, True, TamanoProducto.GRANDE, ["Café", "Leche"], 150),
            Producto(4, "Frappé de Chocolate", "Bebida fría de chocolate", Decimal("5.50"), 2, True, TamanoProducto.GRANDE, ["Café", "Chocolate", "Hielo", "Crema"], 320),
            Producto(5, "Jugo de Naranja", "Jugo natural de naranja", Decimal("3.00"), 2, True, TamanoProducto.MEDIANO, ["Naranja"], 110),
            Producto(6, "Croissant", "Pan francés con mantequilla", Decimal("2.80"), 5, True, None, ["Harina", "Mantequilla", "Huevo"], 231),
            Producto(7, "Cheesecake", "Pastel de queso con fresas", Decimal("4.50"), 3, False, None, ["Queso crema", "Fresas", "Galletas"], 410),
            Producto(8, "Sandwich Club", "Sandwich de pollo, tocino y verduras", Decimal("6.50"), 6, True, None, ["Pan", "Pollo", "Tocino", "Lechuga", "Tomate"], 520),
        ]
        
        self._productos.extend(productos_iniciales)
        self._siguiente_id = max(p.id for p in productos_iniciales) + 1
    
    def obtener_todos(self) -> List[Producto]:
        """Obtiene todos los productos"""
        return self._productos.copy()
    
    def obtener_por_id(self, id: int) -> Optional[Producto]:
        """Obtiene un producto por su ID"""
        return next((p for p in self._productos if p.id == id), None)
    
    def obtener_por_categoria(self, categoria_id: int) -> List[Producto]:
        """Obtiene todos los productos de una categoría específica"""
        return [p for p in self._productos if p.categoria_id == categoria_id]
    
    def obtener_disponibles(self) -> List[Producto]:
        """Obtiene todos los productos disponibles"""
        return [p for p in self._productos if p.disponible]
    
    def agregar(self, producto: Producto) -> bool:
        """Agrega un nuevo producto"""
        try:
            if producto.id == 0:  # Auto-asignar ID si es 0
                producto.id = self._siguiente_id
                self._siguiente_id += 1
            
            # Verificar que no exista un producto con el mismo ID
            if any(p.id == producto.id for p in self._productos):
                return False
            
            self._productos.append(producto)
            return True
        except Exception:
            return False
    
    def actualizar(self, producto: Producto) -> bool:
        """Actualiza un producto existente"""
        try:
            for i, p in enumerate(self._productos):
                if p.id == producto.id:
                    self._productos[i] = producto
                    return True
            return False
        except Exception:
            return False
    
    def eliminar(self, id: int) -> bool:
        """Elimina un producto por su ID"""
        try:
            for i, p in enumerate(self._productos):
                if p.id == id:
                    del self._productos[i]
                    return True
            return False
        except Exception:
            return False
    
    def buscar_por_nombre(self, nombre: str) -> List[Producto]:
        """Busca productos por nombre (búsqueda parcial)"""
        nombre_lower = nombre.lower()
        return [p for p in self._productos if nombre_lower in p.nombre.lower()]

class CategoriaMemoryRepository(ICategoriaRepository):
    """Implementación del repositorio de categorías que almacena datos en memoria"""
    
    def __init__(self):
        self._categorias: List[Categoria] = []
        self._siguiente_id = 1
        self._cargar_datos_iniciales()
    
    def _cargar_datos_iniciales(self):
        """Carga algunas categorías iniciales para demostración"""
        categorias_iniciales = [
            Categoria(1, "Bebidas Calientes", "Cafés, tés y bebidas calientes", TipoCategoria.BEBIDAS_CALIENTES, True),
            Categoria(2, "Bebidas Frías", "Jugos, batidos y bebidas refrescantes", TipoCategoria.BEBIDAS_FRIAS, True),
            Categoria(3, "Postres", "Pasteles, galletas y dulces", TipoCategoria.POSTRES, True),
            Categoria(4, "Snacks", "Bocadillos y aperitivos", TipoCategoria.SNACKS, True),
            Categoria(5, "Desayunos", "Panes, croissants y opciones matutinas", TipoCategoria.DESAYUNOS, True),
            Categoria(6, "Almuerzo", "Sandwiches, ensaladas y comidas principales", TipoCategoria.ALMUERZO, True),
        ]
        
        self._categorias.extend(categorias_iniciales)
        self._siguiente_id = max(c.id for c in categorias_iniciales) + 1
    
    def obtener_todas(self) -> List[Categoria]:
        """Obtiene todas las categorías"""
        return self._categorias.copy()
    
    def obtener_por_id(self, id: int) -> Optional[Categoria]:
        """Obtiene una categoría por su ID"""
        return next((c for c in self._categorias if c.id == id), None)
    
    def obtener_por_tipo(self, tipo: TipoCategoria) -> List[Categoria]:
        """Obtiene categorías por tipo"""
        return [c for c in self._categorias if c.tipo == tipo]
    
    def obtener_activas(self) -> List[Categoria]:
        """Obtiene todas las categorías activas"""
        return [c for c in self._categorias if c.activa]
    
    def agregar(self, categoria: Categoria) -> bool:
        """Agrega una nueva categoría"""
        try:
            if categoria.id == 0:  # Auto-asignar ID si es 0
                categoria.id = self._siguiente_id
                self._siguiente_id += 1
            
            # Verificar que no exista una categoría con el mismo ID
            if any(c.id == categoria.id for c in self._categorias):
                return False
            
            self._categorias.append(categoria)
            return True
        except Exception:
            return False
    
    def actualizar(self, categoria: Categoria) -> bool:
        """Actualiza una categoría existente"""
        try:
            for i, c in enumerate(self._categorias):
                if c.id == categoria.id:
                    self._categorias[i] = categoria
                    return True
            return False
        except Exception:
            return False
    
    def eliminar(self, id: int) -> bool:
        """Elimina una categoría por su ID"""
        try:
            for i, c in enumerate(self._categorias):
                if c.id == id:
                    del self._categorias[i]
                    return True
            return False
        except Exception:
            return False