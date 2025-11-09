from enum import Enum
from dataclasses import dataclass
from typing import Optional
from decimal import Decimal

class TipoCategoria(Enum):
    """Tipos de categorías disponibles en la cafetería"""
    BEBIDAS_CALIENTES = "bebidas_calientes"
    BEBIDAS_FRIAS = "bebidas_frias"
    POSTRES = "postres"
    SNACKS = "snacks"
    DESAYUNOS = "desayunos"
    ALMUERZO = "almuerzo"

class TamanoProducto(Enum):
    """Tamaños disponibles para los productos"""
    PEQUENO = "pequeño"
    MEDIANO = "mediano"
    GRANDE = "grande"
    EXTRA_GRANDE = "extra_grande"

@dataclass
class Categoria:
    """Representa una categoría de productos en la cafetería"""
    id: int
    nombre: str
    descripcion: str
    tipo: TipoCategoria
    activa: bool = True
    
    def __str__(self) -> str:
        return f"{self.nombre} - {self.descripcion}"

@dataclass
class Producto:
    """Representa un producto del menú de la cafetería"""
    id: int
    nombre: str
    descripcion: str
    precio: Decimal
    categoria_id: int
    disponible: bool = True
    tamano: Optional[TamanoProducto] = None
    ingredientes: Optional[list] = None
    calorias: Optional[int] = None
    
    def __post_init__(self):
        """Validaciones después de la inicialización"""
        if self.ingredientes is None:
            self.ingredientes = []
        
        if self.precio <= 0:
            raise ValueError("El precio debe ser mayor a 0")
    
    def __str__(self) -> str:
        tamano_str = f" ({self.tamano.value})" if self.tamano else ""
        disponible_str = "✅" if self.disponible else "❌"
        return f"{disponible_str} {self.nombre}{tamano_str} - ${self.precio:.2f}"
    
    def agregar_ingrediente(self, ingrediente: str) -> None:
        """Agrega un ingrediente al producto"""
        if ingrediente not in self.ingredientes:
            self.ingredientes.append(ingrediente)
    
    def quitar_ingrediente(self, ingrediente: str) -> None:
        """Quita un ingrediente del producto"""
        if ingrediente in self.ingredientes:
            self.ingredientes.remove(ingrediente)