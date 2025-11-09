import json
import os
from typing import List, Optional
from decimal import Decimal
from models.models import Producto, Categoria, TipoCategoria, TamanoProducto
from repositories.interfaces import IProductoRepository, ICategoriaRepository

"""
IMPLEMENTACIÓN CONCRETA DEL PATRÓN REPOSITORIO - ARCHIVOS
=========================================================

Esta implementación demuestra cómo el patrón repositorio puede trabajar
con CUALQUIER fuente de datos, en este caso archivos JSON.

CUÁNDO USAR REPOSITORIOS DE ARCHIVO:
===================================
✅ IDEAL PARA:
- Configuración de aplicación (settings, feature flags)
- Datos de referencia que cambian poco (países, monedas)  
- Prototipado y desarrollo sin base de datos
- Aplicaciones pequeñas sin requisitos de concurrencia
- Import/Export de datos en formato legible
- Backup y versionado de datos con Git

❌ NO USAR PARA:
- Aplicaciones con alta concurrencia (race conditions)
- Datos que cambian frecuentemente  
- Volúmenes grandes (performance)
- Aplicaciones distribuidas
- Datos críticos sin backup automático

CASOS REALES DE USO:
===================
1. APLICACIONES DE CONFIGURACIÓN:
   - Almacenar configuraciones por ambiente
   - Feature flags que no requieren base de datos
   
2. SISTEMAS DE CONTENT MANAGEMENT:
   - Blogs estáticos (Markdown + JSON metadata)
   - Documentación técnica
   
3. HERRAMIENTAS DE DESARROLLO:
   - Configuración de pipelines CI/CD
   - Datos de prueba para testing
   
4. APLICACIONES EMBEBIDAS:
   - IoT devices con almacenamiento limitado
   - Aplicaciones desktop sin instalación de BD
"""

class ProductoFileRepository(IProductoRepository):
    """
    Implementación del repositorio de productos que almacena datos en archivos JSON
    
    PATRÓN REPOSITORIO - IMPLEMENTACIÓN CONCRETA #2:
    ===============================================
    Esta implementación demuestra la FLEXIBILIDAD del patrón repositorio.
    Usa la MISMA INTERFAZ que ProductoMemoryRepository pero con tecnología diferente.
    
    CARACTERÍSTICAS DE ESTA IMPLEMENTACIÓN:
    ======================================
    - Almacenamiento: Archivos JSON en sistema de archivos
    - Persistencia: SÍ - datos sobreviven al reinicio de aplicación
    - Performance: BUENA para volúmenes pequeños/medianos
    - Formato: JSON (legible por humanos, versionable con Git)
    - Transacciones: NO - operaciones no son atómicas
    
    VENTAJAS SOBRE MEMORIA:
    ======================
    - Persistencia: Los datos no se pierden
    - Versionado: Se puede usar Git para trackear cambios
    - Debugging: Archivos JSON son fáciles de inspeccionar
    - Portabilidad: Funciona sin instalación de BD
    
    DESVENTAJAS VS BASE DE DATOS:
    ============================
    - Concurrencia: Sin locks, possible race conditions
    - Escalabilidad: Performance degrada con archivos grandes  
    - Transacciones: Sin atomicidad en operaciones múltiples
    - Indexing: Sin índices para búsquedas complejas
    
    EN PRODUCCIÓN REAL:
    ==================
    Esta implementación se extendería con:
    - File locking para operaciones concurrentes
    - Backup automático antes de modificaciones
    - Compresión para archivos grandes
    - Encriptación para datos sensibles
    - Validación de esquema JSON
    """
    
    def __init__(self, archivo_path: str = "data/productos.json"):
        self.archivo_path = archivo_path
        self._productos: List[Producto] = []
        self._cargar_desde_archivo()
    
    def _cargar_desde_archivo(self):
        """Carga los productos desde el archivo JSON"""
        try:
            if os.path.exists(self.archivo_path):
                with open(self.archivo_path, 'r', encoding='utf-8') as archivo:
                    datos = json.load(archivo)
                    self._productos = [self._dict_a_producto(item) for item in datos]
            else:
                self._productos = []
        except Exception as e:
            print(f"Error al cargar productos desde archivo: {e}")
            self._productos = []
    
    def _guardar_en_archivo(self):
        """Guarda los productos en el archivo JSON"""
        try:
            # Asegurar que el directorio existe
            os.makedirs(os.path.dirname(self.archivo_path), exist_ok=True)
            
            with open(self.archivo_path, 'w', encoding='utf-8') as archivo:
                datos = [self._producto_a_dict(producto) for producto in self._productos]
                json.dump(datos, archivo, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error al guardar productos en archivo: {e}")
    
    def _dict_a_producto(self, data: dict) -> Producto:
        """Convierte un diccionario a objeto Producto"""
        tamano = None
        if data.get('tamano'):
            tamano = TamanoProducto(data['tamano'])
        
        return Producto(
            id=data['id'],
            nombre=data['nombre'],
            descripcion=data['descripcion'],
            precio=Decimal(str(data['precio'])),
            categoria_id=data['categoria_id'],
            disponible=data.get('disponible', True),
            tamano=tamano,
            ingredientes=data.get('ingredientes', []),
            calorias=data.get('calorias')
        )
    
    def _producto_a_dict(self, producto: Producto) -> dict:
        """Convierte un objeto Producto a diccionario"""
        return {
            'id': producto.id,
            'nombre': producto.nombre,
            'descripcion': producto.descripcion,
            'precio': float(producto.precio),
            'categoria_id': producto.categoria_id,
            'disponible': producto.disponible,
            'tamano': producto.tamano.value if producto.tamano else None,
            'ingredientes': producto.ingredientes,
            'calorias': producto.calorias
        }
    
    def obtener_todos(self) -> List[Producto]:
        """Obtiene todos los productos"""
        self._cargar_desde_archivo()  # Recargar para obtener cambios recientes
        return self._productos.copy()
    
    def obtener_por_id(self, id: int) -> Optional[Producto]:
        """Obtiene un producto por su ID"""
        self._cargar_desde_archivo()
        return next((p for p in self._productos if p.id == id), None)
    
    def obtener_por_categoria(self, categoria_id: int) -> List[Producto]:
        """Obtiene todos los productos de una categoría específica"""
        self._cargar_desde_archivo()
        return [p for p in self._productos if p.categoria_id == categoria_id]
    
    def obtener_disponibles(self) -> List[Producto]:
        """Obtiene todos los productos disponibles"""
        self._cargar_desde_archivo()
        return [p for p in self._productos if p.disponible]
    
    def agregar(self, producto: Producto) -> bool:
        """Agrega un nuevo producto"""
        try:
            self._cargar_desde_archivo()
            
            # Verificar que no exista un producto con el mismo ID
            if any(p.id == producto.id for p in self._productos):
                return False
            
            self._productos.append(producto)
            self._guardar_en_archivo()
            return True
        except Exception:
            return False
    
    def actualizar(self, producto: Producto) -> bool:
        """Actualiza un producto existente"""
        try:
            self._cargar_desde_archivo()
            for i, p in enumerate(self._productos):
                if p.id == producto.id:
                    self._productos[i] = producto
                    self._guardar_en_archivo()
                    return True
            return False
        except Exception:
            return False
    
    def eliminar(self, id: int) -> bool:
        """Elimina un producto por su ID"""
        try:
            self._cargar_desde_archivo()
            for i, p in enumerate(self._productos):
                if p.id == id:
                    del self._productos[i]
                    self._guardar_en_archivo()
                    return True
            return False
        except Exception:
            return False
    
    def buscar_por_nombre(self, nombre: str) -> List[Producto]:
        """Busca productos por nombre (búsqueda parcial)"""
        self._cargar_desde_archivo()
        nombre_lower = nombre.lower()
        return [p for p in self._productos if nombre_lower in p.nombre.lower()]

class CategoriaFileRepository(ICategoriaRepository):
    """Implementación del repositorio de categorías que almacena datos en archivos JSON"""
    
    def __init__(self, archivo_path: str = "data/categorias.json"):
        self.archivo_path = archivo_path
        self._categorias: List[Categoria] = []
        self._cargar_desde_archivo()
    
    def _cargar_desde_archivo(self):
        """Carga las categorías desde el archivo JSON"""
        try:
            if os.path.exists(self.archivo_path):
                with open(self.archivo_path, 'r', encoding='utf-8') as archivo:
                    datos = json.load(archivo)
                    self._categorias = [self._dict_a_categoria(item) for item in datos]
            else:
                self._categorias = []
        except Exception as e:
            print(f"Error al cargar categorías desde archivo: {e}")
            self._categorias = []
    
    def _guardar_en_archivo(self):
        """Guarda las categorías en el archivo JSON"""
        try:
            # Asegurar que el directorio existe
            os.makedirs(os.path.dirname(self.archivo_path), exist_ok=True)
            
            with open(self.archivo_path, 'w', encoding='utf-8') as archivo:
                datos = [self._categoria_a_dict(categoria) for categoria in self._categorias]
                json.dump(datos, archivo, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error al guardar categorías en archivo: {e}")
    
    def _dict_a_categoria(self, data: dict) -> Categoria:
        """Convierte un diccionario a objeto Categoria"""
        return Categoria(
            id=data['id'],
            nombre=data['nombre'],
            descripcion=data['descripcion'],
            tipo=TipoCategoria(data['tipo']),
            activa=data.get('activa', True)
        )
    
    def _categoria_a_dict(self, categoria: Categoria) -> dict:
        """Convierte un objeto Categoria a diccionario"""
        return {
            'id': categoria.id,
            'nombre': categoria.nombre,
            'descripcion': categoria.descripcion,
            'tipo': categoria.tipo.value,
            'activa': categoria.activa
        }
    
    def obtener_todas(self) -> List[Categoria]:
        """Obtiene todas las categorías"""
        self._cargar_desde_archivo()
        return self._categorias.copy()
    
    def obtener_por_id(self, id: int) -> Optional[Categoria]:
        """Obtiene una categoría por su ID"""
        self._cargar_desde_archivo()
        return next((c for c in self._categorias if c.id == id), None)
    
    def obtener_por_tipo(self, tipo: TipoCategoria) -> List[Categoria]:
        """Obtiene categorías por tipo"""
        self._cargar_desde_archivo()
        return [c for c in self._categorias if c.tipo == tipo]
    
    def obtener_activas(self) -> List[Categoria]:
        """Obtiene todas las categorías activas"""
        self._cargar_desde_archivo()
        return [c for c in self._categorias if c.activa]
    
    def agregar(self, categoria: Categoria) -> bool:
        """Agrega una nueva categoría"""
        try:
            self._cargar_desde_archivo()
            
            # Verificar que no exista una categoría con el mismo ID
            if any(c.id == categoria.id for c in self._categorias):
                return False
            
            self._categorias.append(categoria)
            self._guardar_en_archivo()
            return True
        except Exception:
            return False
    
    def actualizar(self, categoria: Categoria) -> bool:
        """Actualiza una categoría existente"""
        try:
            self._cargar_desde_archivo()
            for i, c in enumerate(self._categorias):
                if c.id == categoria.id:
                    self._categorias[i] = categoria
                    self._guardar_en_archivo()
                    return True
            return False
        except Exception:
            return False
    
    def eliminar(self, id: int) -> bool:
        """Elimina una categoría por su ID"""
        try:
            self._cargar_desde_archivo()
            for i, c in enumerate(self._categorias):
                if c.id == id:
                    del self._categorias[i]
                    self._guardar_en_archivo()
                    return True
            return False
        except Exception:
            return False