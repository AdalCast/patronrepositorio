from abc import ABC, abstractmethod
from typing import List, Optional
from models.models import Producto, Categoria, TipoCategoria

"""
INTERFACES DEL PATRÓN REPOSITORIO
================================

Las interfaces definen el CONTRATO que deben cumplir todas las implementaciones
de repositorios. Esto es el CORAZÓN del patrón repositorio.

PRINCIPIOS APLICADOS:
====================
1. DEPENDENCY INVERSION PRINCIPLE (DIP):
   - Los módulos de alto nivel (MenuService) no dependen de módulos de bajo nivel (FileRepository)
   - Ambos dependen de abstracciones (IProductoRepository)

2. INTERFACE SEGREGATION PRINCIPLE (ISP):  
   - Interfaces específicas y cohesivas para cada entidad
   - Los clientes no dependen de métodos que no usan

3. OPEN/CLOSED PRINCIPLE (OCP):
   - Abierto para extensión: Se pueden agregar nuevas implementaciones
   - Cerrado para modificación: Las interfaces existentes no cambian

EN PRODUCCIÓN REAL:
==================
Estas interfaces permitirían implementaciones como:
- DatabaseProductoRepository (PostgreSQL, MySQL, etc.)
- APIProductoRepository (servicios REST, GraphQL)
- CacheProductoRepository (Redis, Memcached) 
- HybridProductoRepository (combina múltiples fuentes)
- MockProductoRepository (para testing)
"""

class IProductoRepository(ABC):
    """
    Interfaz que define el contrato para el repositorio de productos
    
    PATRÓN REPOSITORIO - CONTRATO PRINCIPAL:
    =======================================
    Esta interfaz abstrae TODAS las operaciones de persistencia para productos.
    Cualquier clase que implemente esta interfaz debe proporcionar:
    
    1. OPERACIONES CRUD BÁSICAS:
       - obtener_todos(): Listar productos
       - obtener_por_id(): Buscar por clave primaria
       - agregar(): Crear nuevo producto  
       - actualizar(): Modificar producto existente
       - eliminar(): Borrar producto
    
    2. CONSULTAS ESPECIALIZADAS:
       - obtener_por_categoria(): Filtrado por relación
       - obtener_disponibles(): Filtrado por estado
       - buscar_por_nombre(): Búsqueda textual
    
    BENEFICIOS DE LA ABSTRACCIÓN:
    ============================
    - MenuService puede trabajar con CUALQUIER implementación
    - Testing fácil con mocks que implementen esta interfaz
    - Cambio de tecnología de persistencia transparente
    - Desarrollo en paralelo: UI usa mocks mientras backend implementa BD real
    """
    
    @abstractmethod
    def obtener_todos(self) -> List[Producto]:
        """Obtiene todos los productos"""
        pass
    
    @abstractmethod
    def obtener_por_id(self, id: int) -> Optional[Producto]:
        """Obtiene un producto por su ID"""
        pass
    
    @abstractmethod
    def obtener_por_categoria(self, categoria_id: int) -> List[Producto]:
        """Obtiene todos los productos de una categoría específica"""
        pass
    
    @abstractmethod
    def obtener_disponibles(self) -> List[Producto]:
        """Obtiene todos los productos disponibles"""
        pass
    
    @abstractmethod
    def agregar(self, producto: Producto) -> bool:
        """Agrega un nuevo producto"""
        pass
    
    @abstractmethod
    def actualizar(self, producto: Producto) -> bool:
        """Actualiza un producto existente"""
        pass
    
    @abstractmethod
    def eliminar(self, id: int) -> bool:
        """Elimina un producto por su ID"""
        pass
    
    @abstractmethod
    def buscar_por_nombre(self, nombre: str) -> List[Producto]:
        """Busca productos por nombre (búsqueda parcial)"""
        pass

class ICategoriaRepository(ABC):
    """Interfaz que define el contrato para el repositorio de categorías"""
    
    @abstractmethod
    def obtener_todas(self) -> List[Categoria]:
        """Obtiene todas las categorías"""
        pass
    
    @abstractmethod
    def obtener_por_id(self, id: int) -> Optional[Categoria]:
        """Obtiene una categoría por su ID"""
        pass
    
    @abstractmethod
    def obtener_por_tipo(self, tipo: TipoCategoria) -> List[Categoria]:
        """Obtiene categorías por tipo"""
        pass
    
    @abstractmethod
    def obtener_activas(self) -> List[Categoria]:
        """Obtiene todas las categorías activas"""
        pass
    
    @abstractmethod
    def agregar(self, categoria: Categoria) -> bool:
        """Agrega una nueva categoría"""
        pass
    
    @abstractmethod
    def actualizar(self, categoria: Categoria) -> bool:
        """Actualiza una categoría existente"""
        pass
    
    @abstractmethod
    def eliminar(self, id: int) -> bool:
        """Elimina una categoría por su ID"""
        pass