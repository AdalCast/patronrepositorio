# 🏪 Sistema de Menú de Cafetería - Patrón Repositorio

Un proyecto educativo que demuestra la implementación del **Patrón Repositorio** en Python a través de un sistema de menú de cafetería.

## 🎯 Objetivo

Mostrar cómo el patrón repositorio permite:
- ✅ Separar la lógica de acceso a datos de la lógica de negocio
- ✅ Intercambiar fuentes de datos sin modificar el código cliente
- ✅ Facilitar el testing y mantenimiento del código
- ✅ Crear una interfaz común para diferentes implementaciones de persistencia

## 🏗️ Arquitectura del Proyecto

```
patronRepositorio/
├── 📁 models/                  # Modelos de dominio
│   ├── __init__.py
│   └── models.py              # Producto, Categoria, Enums
│
├── 📁 repositories/           # Implementaciones del patrón
│   ├── __init__.py
│   ├── interfaces.py         # Contratos (ABC)
│   ├── memory_repository.py  # Implementación en memoria
│   └── file_repository.py    # Implementación con archivos JSON
│
├── 📁 services/              # Lógica de negocio
│   ├── __init__.py
│   └── menu_service.py       # Servicio del menú
│
├── 📁 data/                  # Datos de prueba
│   ├── productos.json        # Productos de la cafetería
│   └── categorias.json       # Categorías disponibles
│
├── main.py                   # Aplicación principal
└── README.md                 # Este archivo
```

## 🔧 Componentes Principales

### 🎨 Modelos (`models/models.py`)
- **Producto**: Representa un artículo del menú
- **Categoria**: Agrupa productos por tipo
- **Enums**: TipoCategoria, TamanoProducto

### 🔄 Repositorios (`repositories/`)
- **IProductoRepository**: Interface que define el contrato
- **ICategoriaRepository**: Interface para categorías
- **ProductoMemoryRepository**: Datos almacenados en memoria
- **ProductoFileRepository**: Datos almacenados en archivos JSON

### 🎯 Servicios (`services/menu_service.py`)
- **MenuService**: Lógica de negocio que utiliza los repositorios
- Operaciones: búsqueda, filtrado, estadísticas, recomendaciones

## 🚀 Ejecución del Proyecto

### Prerequisitos
- Python 3.7 o superior

### Ejecutar la aplicación
```bash
cd patronRepositorio
python main.py
```

## 📋 Funcionalidades del Menú Interactivo

1. **📖 Ver menú completo** - Muestra todos los productos organizados por categorías
2. **🔍 Buscar productos** - Búsqueda por nombre
3. **📂 Ver productos por categoría** - Filtro por categoría específica
4. **🏷️ Ver productos por tipo** - Filtro por tipo de categoría
5. **💰 Filtrar por precio** - Rango de precios personalizable
6. **🍃 Productos bajos en calorías** - Filtro nutricional
7. **ℹ️ Detalles de un producto** - Información completa + recomendaciones
8. **📊 Estadísticas del menú** - Métricas y resumen
9. **🔄 Cambiar repositorio** - Demostración del patrón (memoria ↔ archivo)
10. **❓ Información del patrón repositorio** - Documentación educativa

## 🎓 Demostración del Patrón Repositorio

### Cambio de Fuente de Datos
El sistema permite alternar entre:

- **💾 Repositorio en Memoria**: Los datos se crean y mantienen en RAM
- **📁 Repositorio de Archivos JSON**: Los datos se leen/escriben desde archivos

### Ventajas Observables
1. **Transparencia**: El servicio MenuService no cambia al alternar repositorios
2. **Flexibilidad**: Agregar nuevas fuentes de datos (base de datos, API, etc.)
3. **Testing**: Fácil crear mocks para pruebas unitarias
4. **Mantenimiento**: Cambios en persistencia no afectan lógica de negocio

## 📖 Documentación del Patrón

### Comentarios Explicativos
El código incluye comentarios detallados que explican:

- **🎯 Dónde se aplica el patrón**: Interfaces, implementaciones, inyección de dependencias
- **🔧 Cómo funciona**: Inversión de dependencias, intercambiabilidad de implementaciones  
- **🏭 Uso en producción**: Ejemplos reales de e-commerce, microservicios, aplicaciones móviles
- **⚡ Beneficios observables**: Mantenibilidad, testabilidad, escalabilidad

### Casos de Uso Reales
Ver `CASOS_USO_REALES.md` para ejemplos detallados de:

- **🛒 E-commerce**: Amazon, MercadoLibre (MySQL + Redis + Elasticsearch)
- **📱 Microservicios**: Netflix, Uber (servicios independientes)
- **🏦 Aplicaciones Financieras**: Bancos (múltiples fuentes por regulaciones)
- **📱 Apps Móviles**: WhatsApp, Instagram (sync local/remoto)
- **🎮 Juegos Online**: Fortnite (diferentes tipos de persistencia)
- **🏠 Sistemas IoT**: Tesla, Smart Homes (múltiples protocolos)

## 📊 Datos de Ejemplo

### Categorías Incluidas
- ☕ **Bebidas Calientes**: Cafés, tés
- 🧊 **Bebidas Frías**: Jugos, batidos, frappés
- 🍰 **Postres**: Cheesecake, brownies, tiramisú
- 🥨 **Snacks**: Muffins, galletas
- 🥐 **Desayunos**: Croissants, tostadas francesas
- 🥪 **Almuerzo**: Sandwiches, ensaladas, wraps

### Productos de Muestra (20 productos)
Cada producto incluye:
- ID único, nombre, descripción
- Precio, categoría, disponibilidad
- Tamaño (cuando aplica)
- Lista de ingredientes
- Información nutricional (calorías)

## 🏆 Conceptos Aplicados

### Patrón Repositorio
- **Encapsulación**: Lógica de acceso a datos aislada
- **Abstracción**: Interfaces comunes (ABC)
- **Polimorfismo**: Múltiples implementaciones
- **Inversión de Dependencias**: ServiceLayer → Interface ← Repository

### Principios SOLID
- **Single Responsibility**: Cada clase tiene una responsabilidad específica
- **Open/Closed**: Abierto para extensión (nuevos repositorios)
- **Liskov Substitution**: Las implementaciones son intercambiables
- **Interface Segregation**: Interfaces específicas y cohesivas
- **Dependency Inversion**: Dependencia de abstracciones, no de concreciones

### Buenas Prácticas Python
- **Type Hints**: Tipado estático para mayor claridad
- **Dataclasses**: Modelos de datos limpios
- **Enums**: Constantes tipadas
- **Exception Handling**: Manejo robusto de errores
- **Documentation**: Docstrings y comentarios explicativos

## 🎯 Casos de Uso Educativos

Este proyecto es ideal para:
- 📚 **Estudiantes**: Aprender patrones de diseño
- 👨‍💻 **Desarrolladores**: Referencia de implementación
- 🏢 **Equipos**: Ejemplo de arquitectura limpia
- 🎓 **Instructores**: Material didáctico interactivo

## 🚀 Posibles Extensiones

### Nuevos Repositorios
- **DatabaseRepository**: Conexión a PostgreSQL/MySQL
- **APIRepository**: Consumo de servicios REST
- **CacheRepository**: Implementación con Redis

### Nuevas Funcionalidades
- **Sistema de pedidos**: Carrito de compras
- **Gestión de inventario**: Control de stock
- **Reportes**: Análisis de ventas
- **Configuración**: Archivo de configuración

## 📝 Notas de Implementación

### Manejo de Archivos JSON
- Los archivos se crean automáticamente si no existen
- Codificación UTF-8 para caracteres especiales
- Validación de tipos al convertir JSON ↔ Objetos

### Gestión de Errores
- Try/catch en operaciones críticas
- Mensajes de error descriptivos
- Fallback a estados seguros

### Performance
- Carga lazy de datos desde archivos
- Cache interno en repositorios de memoria
- Operaciones optimizadas para listas pequeñas/medianas

---

**Autor**: Asistente de IA  
**Fecha**: Noviembre 2025  
**Propósito**: Educativo - Demostración del Patrón Repositorio  
**Licencia**: Uso libre para fines educativos