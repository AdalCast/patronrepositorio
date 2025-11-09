#!/usr/bin/env python3
"""
Sistema de Menú de Cafetería - Demostración del Patrón Repositorio
================================================================

Este proyecto demuestra la implementación del patrón repositorio con:
- Diferentes fuentes de datos (memoria y archivos JSON)
- Interfaz común para el acceso a datos
- Servicio de lógica de negocio
- Menú interactivo para la demostración

PATRÓN REPOSITORIO EN ACCIÓN:
============================
El patrón repositorio se implementa aquí de la siguiente manera:

1. INTERFACES (Contratos):
   - IProductoRepository e ICategoriaRepository definen qué operaciones 
     debe soportar cualquier repositorio (CRUD + búsquedas específicas)

2. IMPLEMENTACIONES CONCRETAS:
   - ProductoMemoryRepository: Almacena datos en RAM (ideal para testing)
   - ProductoFileRepository: Persiste en archivos JSON (datos permanentes)
   - En producción real se agregarían: DatabaseRepository, APIRepository, etc.

3. SERVICIO DE APLICACIÓN:
   - MenuService depende SOLO de las interfaces, NO de implementaciones concretas
   - Esto permite cambiar la fuente de datos sin modificar la lógica de negocio

4. INYECCIÓN DE DEPENDENCIAS:
   - El servicio recibe los repositorios en su constructor
   - Permite testing fácil con mocks y flexibilidad en producción

USO EN ENTORNOS REALES:
=======================
- E-commerce: ProductRepository puede ser MySQL para productos, Redis para caché
- Microservicios: Cada servicio tiene su repositorio, abstrae la persistencia
- Testing: Repositorios en memoria para pruebas rápidas, BD real para integración
- Cloud: Repositorios que alternan entre local/S3/Azure según configuración
- Legacy: Envolver sistemas antiguos con interface moderna del repositorio

Autor: Asistente de IA
Fecha: Noviembre 2025
"""

import sys
import os
from decimal import Decimal
from typing import Optional

# Agregar el directorio raíz al path para importar módulos
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from models.models import TipoCategoria
from repositories.memory_repository import ProductoMemoryRepository, CategoriaMemoryRepository
from repositories.file_repository import ProductoFileRepository, CategoriaFileRepository
from services.menu_service import MenuService

class CafeteriaApp:
    """Aplicación principal del sistema de cafetería"""
    
    def __init__(self):
        self.menu_service_memoria = None
        self.menu_service_archivo = None
        self.repositorio_actual = "memoria"
        self.configurar_repositorios()
    
    def configurar_repositorios(self):
        """
        Configura los diferentes tipos de repositorios
        
        PATRÓN REPOSITORIO EN ACCIÓN - CONFIGURACIÓN:
        ============================================
        Aquí se demuestra cómo el patrón repositorio permite múltiples 
        implementaciones de almacenamiento de datos:
        
        1. REPOSITORIO EN MEMORIA:
           - Ideal para: Testing, desarrollo, datos temporales
           - Ventajas: Rapidez, sin dependencias externas
           - Desventajas: Los datos se pierden al cerrar la aplicación
           
        2. REPOSITORIO DE ARCHIVOS:
           - Ideal para: Persistencia simple, configuración, prototipado
           - Ventajas: Datos permanentes, legible por humanos
           - Desventajas: No escalable para grandes volúmenes
           
        EN PRODUCCIÓN REAL SE AGREGARÍAN:
        ================================
        - DatabaseRepository(PostgreSQL/MySQL): Para aplicaciones robustas
        - APIRepository(REST/GraphQL): Para datos externos o microservicios  
        - CacheRepository(Redis/Memcached): Para performance
        - CloudRepository(AWS S3/Azure): Para almacenamiento distribuido
        - HybridRepository: Combina múltiples fuentes con fallbacks
        
        INYECCIÓN DE DEPENDENCIAS:
        =========================
        El MenuService recibe las implementaciones concretas pero trabaja 
        solo con las interfaces. Esto permite:
        - Cambiar implementaciones sin modificar MenuService
        - Testing fácil con repositorios mock
        - Configuración flexible según entorno (dev/test/prod)
        """
        try:
            # REPOSITORIOS EN MEMORIA
            # ======================
            # Datos almacenados en RAM - perfectos para testing y desarrollo
            producto_repo_memoria = ProductoMemoryRepository()
            categoria_repo_memoria = CategoriaMemoryRepository()
            # INYECCIÓN DE DEPENDENCIAS: MenuService depende de interfaces, no implementaciones
            self.menu_service_memoria = MenuService(producto_repo_memoria, categoria_repo_memoria)
            
            # REPOSITORIOS DE ARCHIVO
            # ======================  
            # Datos persistentes en JSON - apropiados para configuración y prototipado
            producto_repo_archivo = ProductoFileRepository()
            categoria_repo_archivo = CategoriaFileRepository()
            # MISMO SERVICIO, DIFERENTE IMPLEMENTACIÓN: Demuestra la flexibilidad del patrón
            self.menu_service_archivo = MenuService(producto_repo_archivo, categoria_repo_archivo)
            
            print("✅ Repositorios configurados correctamente")
            print("💡 Patrón Repositorio: Múltiples fuentes de datos, interfaz uniforme")
        except Exception as e:
            print(f"❌ Error al configurar repositorios: {e}")
            sys.exit(1)
    
    def obtener_menu_service_actual(self):
        """
        Obtiene el servicio de menú actual según el repositorio seleccionado
        
        DEMOSTRACIÓN DEL PATRÓN REPOSITORIO:
        ===================================
        Esta función demuestra la INTERCAMBIABILIDAD de implementaciones.
        El código cliente (las funciones del menú) no saben ni necesitan 
        saber qué tipo de repositorio están usando.
        
        MISMA INTERFAZ, DIFERENTES IMPLEMENTACIONES:
        - menu_service_memoria: Usa repositorios en RAM
        - menu_service_archivo: Usa repositorios en archivos JSON
        
        EN PRODUCCIÓN REAL:
        ==================
        Esto se manejaría típicamente con:
        - Variables de entorno (DATABASE_URL, CACHE_ENABLED, etc.)
        - Archivos de configuración por ambiente
        - Dependency Injection Containers (en frameworks como FastAPI)
        - Factory patterns para crear repositorios apropiados
        
        Ejemplo real:
        if os.getenv('ENV') == 'production':
            return MenuService(DatabaseRepository(), RedisRepository())
        elif os.getenv('ENV') == 'testing': 
            return MenuService(MockRepository(), MockRepository())
        """
        return self.menu_service_memoria if self.repositorio_actual == "memoria" else self.menu_service_archivo
    
    def mostrar_banner(self):
        """Muestra el banner de bienvenida"""
        print("\n" + "="*60)
        print("🏪  SISTEMA DE MENÚ DE CAFETERÍA")
        print("📋  Demostración del Patrón Repositorio")
        print("="*60)
        print(f"📊 Repositorio actual: {self.repositorio_actual.upper()}")
        print("="*60)
    
    def mostrar_menu_principal(self):
        """Muestra el menú principal de opciones"""
        print("\n📋 MENÚ PRINCIPAL:")
        print("1.  📖 Ver menú completo")
        print("2.  🔍 Buscar productos")
        print("3.  📂 Ver productos por categoría")
        print("4.  🏷️  Ver productos por tipo")
        print("5.  💰 Filtrar por precio")
        print("6.  🍃 Productos bajos en calorías")
        print("7.  ℹ️  Detalles de un producto")
        print("8.  📊 Estadísticas del menú")
        print("9.  🔄 Cambiar repositorio")
        print("10. ❓ Información del patrón repositorio")
        print("0.  🚪 Salir")
        print("-" * 40)
    
    def ver_menu_completo(self):
        """Muestra el menú completo organizado por categorías"""
        menu_service = self.obtener_menu_service_actual()
        menu = menu_service.obtener_menu_completo()
        
        if not menu:
            print("❌ No hay productos disponibles en el menú")
            return
        
        print("\n🍽️  MENÚ COMPLETO DE LA CAFETERÍA")
        print("=" * 50)
        
        for categoria, productos in menu.items():
            print(f"\n📂 {categoria.upper()}")
            print("-" * 30)
            for producto in productos:
                calorias_info = f" ({producto.calorias} cal)" if producto.calorias else ""
                print(f"  {producto}{calorias_info}")
                print(f"     📝 {producto.descripcion}")
    
    def buscar_productos(self):
        """Permite buscar productos por nombre"""
        termino = input("\n🔍 Ingrese el término a buscar: ").strip()
        if not termino:
            print("❌ Debe ingresar un término de búsqueda")
            return
        
        menu_service = self.obtener_menu_service_actual()
        productos = menu_service.buscar_productos(termino)
        
        if not productos:
            print(f"❌ No se encontraron productos que contengan '{termino}'")
            return
        
        print(f"\n🔍 RESULTADOS DE BÚSQUEDA PARA '{termino.upper()}':")
        print("-" * 40)
        for producto in productos:
            estado = "✅ Disponible" if producto.disponible else "❌ No disponible"
            print(f"🆔 {producto.id:2d} | {producto.nombre} - ${producto.precio:.2f}")
            print(f"     📝 {producto.descripcion}")
            print(f"     📊 {estado}")
    
    def ver_productos_por_categoria(self):
        """Muestra productos de una categoría específica"""
        menu_service = self.obtener_menu_service_actual()
        categorias = menu_service.obtener_todas_las_categorias()
        
        if not categorias:
            print("❌ No hay categorías disponibles")
            return
        
        print("\n📂 CATEGORÍAS DISPONIBLES:")
        for i, categoria in enumerate(categorias, 1):
            print(f"{i}. {categoria.nombre} - {categoria.descripcion}")
        
        try:
            opcion = int(input("\n📂 Seleccione una categoría (número): "))
            if 1 <= opcion <= len(categorias):
                categoria = categorias[opcion - 1]
                productos = menu_service.obtener_productos_por_categoria(categoria.id)
                
                if not productos:
                    print(f"❌ No hay productos disponibles en {categoria.nombre}")
                    return
                
                print(f"\n📂 PRODUCTOS DE '{categoria.nombre.upper()}':")
                print("-" * 40)
                for producto in productos:
                    print(f"  {producto}")
                    print(f"     📝 {producto.descripcion}")
            else:
                print("❌ Opción inválida")
        except ValueError:
            print("❌ Debe ingresar un número válido")
    
    def ver_productos_por_tipo(self):
        """Muestra productos filtrados por tipo de categoría"""
        print("\n🏷️  TIPOS DE CATEGORÍA:")
        tipos = list(TipoCategoria)
        for i, tipo in enumerate(tipos, 1):
            nombre_tipo = tipo.value.replace("_", " ").title()
            print(f"{i}. {nombre_tipo}")
        
        try:
            opcion = int(input("\n🏷️ Seleccione un tipo (número): "))
            if 1 <= opcion <= len(tipos):
                tipo_seleccionado = tipos[opcion - 1]
                menu_service = self.obtener_menu_service_actual()
                productos = menu_service.obtener_productos_por_tipo_categoria(tipo_seleccionado)
                
                if not productos:
                    nombre_tipo = tipo_seleccionado.value.replace("_", " ").title()
                    print(f"❌ No hay productos disponibles en {nombre_tipo}")
                    return
                
                nombre_tipo = tipo_seleccionado.value.replace("_", " ").title()
                print(f"\n🏷️ PRODUCTOS DE TIPO '{nombre_tipo.upper()}':")
                print("-" * 40)
                for producto in productos:
                    print(f"  {producto}")
            else:
                print("❌ Opción inválida")
        except ValueError:
            print("❌ Debe ingresar un número válido")
    
    def filtrar_por_precio(self):
        """Filtra productos por rango de precios"""
        try:
            precio_min_str = input("\n💰 Precio mínimo (Enter para omitir): ").strip()
            precio_max_str = input("💰 Precio máximo (Enter para omitir): ").strip()
            
            precio_min = Decimal(precio_min_str) if precio_min_str else None
            precio_max = Decimal(precio_max_str) if precio_max_str else None
            
            menu_service = self.obtener_menu_service_actual()
            productos = menu_service.filtrar_productos_por_precio(precio_min, precio_max)
            
            if not productos:
                print("❌ No se encontraron productos en ese rango de precio")
                return
            
            print(f"\n💰 PRODUCTOS FILTRADOS POR PRECIO:")
            if precio_min and precio_max:
                print(f"💵 Rango: ${precio_min:.2f} - ${precio_max:.2f}")
            elif precio_min:
                print(f"💵 Desde: ${precio_min:.2f}")
            elif precio_max:
                print(f"💵 Hasta: ${precio_max:.2f}")
            print("-" * 40)
            
            for producto in productos:
                print(f"  {producto}")
        except ValueError:
            print("❌ Debe ingresar precios válidos")
    
    def productos_bajos_calorias(self):
        """Muestra productos con pocas calorías"""
        try:
            max_calorias = int(input("\n🍃 Máximo de calorías: "))
            menu_service = self.obtener_menu_service_actual()
            productos = menu_service.obtener_productos_por_calorias(max_calorias)
            
            if not productos:
                print(f"❌ No hay productos con {max_calorias} calorías o menos")
                return
            
            print(f"\n🍃 PRODUCTOS CON MÁXIMO {max_calorias} CALORÍAS:")
            print("-" * 40)
            for producto in productos:
                calorias_info = f" ({producto.calorias} cal)" if producto.calorias else " (sin info)"
                print(f"  {producto}{calorias_info}")
        except ValueError:
            print("❌ Debe ingresar un número válido")
    
    def ver_detalles_producto(self):
        """Muestra los detalles completos de un producto"""
        try:
            producto_id = int(input("\n🆔 Ingrese el ID del producto: "))
            menu_service = self.obtener_menu_service_actual()
            detalles = menu_service.obtener_producto_detalle(producto_id)
            
            if not detalles:
                print(f"❌ No se encontró el producto con ID {producto_id}")
                return
            
            producto = detalles['producto']
            categoria = detalles['categoria']
            
            print(f"\n📋 DETALLES DEL PRODUCTO")
            print("=" * 40)
            print(f"🆔 ID: {producto.id}")
            print(f"📛 Nombre: {producto.nombre}")
            print(f"📝 Descripción: {producto.descripcion}")
            print(f"💰 Precio: ${producto.precio:.2f}")
            print(f"📂 Categoría: {categoria.nombre if categoria else 'Sin categoría'}")
            print(f"📊 Estado: {'✅ Disponible' if producto.disponible else '❌ No disponible'}")
            
            if producto.tamano:
                print(f"📏 Tamaño: {producto.tamano.value}")
            
            if producto.calorias:
                print(f"🔥 Calorías: {producto.calorias}")
            
            if producto.ingredientes:
                print(f"🥘 Ingredientes: {', '.join(producto.ingredientes)}")
            
            # Mostrar productos similares
            similares = menu_service.recomendar_productos_similares(producto_id)
            if similares:
                print(f"\n💡 PRODUCTOS SIMILARES:")
                for similar in similares:
                    print(f"  • {similar.nombre} - ${similar.precio:.2f}")
        
        except ValueError:
            print("❌ Debe ingresar un número válido")
    
    def mostrar_estadisticas(self):
        """Muestra estadísticas del menú"""
        menu_service = self.obtener_menu_service_actual()
        stats = menu_service.obtener_estadisticas_menu()
        
        print(f"\n📊 ESTADÍSTICAS DEL MENÚ ({self.repositorio_actual.upper()})")
        print("=" * 50)
        print(f"📦 Total de productos: {stats['total_productos']}")
        print(f"✅ Productos disponibles: {stats['productos_disponibles']}")
        print(f"📂 Total de categorías: {stats['total_categorias']}")
        print(f"🟢 Categorías activas: {stats['categorias_activas']}")
        print(f"💰 Precio promedio: ${stats['precio_promedio']:.2f}")
        
        if stats['producto_mas_caro']:
            print(f"💎 Más caro: {stats['producto_mas_caro'].nombre} (${stats['producto_mas_caro'].precio:.2f})")
        
        if stats['producto_mas_barato']:
            print(f"💵 Más barato: {stats['producto_mas_barato'].nombre} (${stats['producto_mas_barato'].precio:.2f})")
        
        if stats['productos_por_categoria']:
            print(f"\n📂 PRODUCTOS POR CATEGORÍA:")
            for categoria, cantidad in stats['productos_por_categoria'].items():
                print(f"  • {categoria}: {cantidad} productos")
    
    def cambiar_repositorio(self):
        """
        Permite cambiar entre repositorio de memoria y archivo
        
        DEMOSTRACIÓN PRÁCTICA DEL PATRÓN REPOSITORIO:
        ============================================
        Esta función demuestra la característica MÁS IMPORTANTE del patrón:
        LA CAPACIDAD DE INTERCAMBIAR FUENTES DE DATOS SIN MODIFICAR EL CÓDIGO CLIENTE
        
        ¿Qué sucede al cambiar?:
        - Los datos pueden venir de fuentes completamente diferentes
        - La interfaz de usuario permanece IDÉNTICA
        - MenuService no necesita saber de dónde vienen los datos
        - Las operaciones (buscar, filtrar, etc.) funcionan igual
        
        CASOS REALES DE INTERCAMBIO:
        ===========================
        1. DESARROLLO → PRODUCCIÓN:
           - Dev: Repositorio local (SQLite, archivos)
           - Prod: Repositorio en cloud (PostgreSQL en AWS RDS)
           
        2. PERFORMANCE OPTIMIZATION:
           - Lento: Direct DB queries
           - Rápido: Cached repository (Redis + DB fallback)
           
        3. TESTING STRATEGIES:
           - Unit tests: Mock repositories (datos predecibles)
           - Integration tests: In-memory repositories (aislamiento)
           - E2E tests: Real database repositories
           
        4. MULTI-TENANCY:
           - Tenant A: MySQL repository
           - Tenant B: PostgreSQL repository  
           - Tenant C: MongoDB repository
           
        5. DATA MIGRATION:
           - Old system: Legacy API repository
           - New system: Modern database repository
           - Transition: Hybrid repository (reads from both)
        """
        print(f"\n🔄 CAMBIO DE REPOSITORIO")
        print(f"📊 Repositorio actual: {self.repositorio_actual.upper()}")
        print("1. 💾 Repositorio en Memoria")
        print("2. 📁 Repositorio de Archivos JSON")
        print()
        print("💡 PATRÓN REPOSITORIO EN ACCIÓN:")
        print("   Al cambiar, observe cómo los datos pueden venir de")
        print("   fuentes diferentes pero la funcionalidad es idéntica")
        
        try:
            opcion = input("\n🔄 Seleccione el repositorio (1-2): ").strip()
            if opcion == "1":
                self.repositorio_actual = "memoria"
                print("✅ Cambiado a repositorio en memoria")
                print("   💾 Datos almacenados en RAM (temporales)")
            elif opcion == "2":
                self.repositorio_actual = "archivo"
                print("✅ Cambiado a repositorio de archivos JSON")  
                print("   📁 Datos persistentes en disco")
            else:
                print("❌ Opción inválida")
        except Exception as e:
            print(f"❌ Error al cambiar repositorio: {e}")
    
    def mostrar_info_patron(self):
        """Muestra información sobre el patrón repositorio"""
        print(f"\n📚 INFORMACIÓN DEL PATRÓN REPOSITORIO")
        print("=" * 50)
        print("🎯 PROPÓSITO:")
        print("  El patrón repositorio encapsula la lógica necesaria para acceder")
        print("  a fuentes de datos. Centraliza funciones comunes de acceso a datos.")
        print()
        print("✅ VENTAJAS:")
        print("  • Separación de la lógica de acceso a datos")
        print("  • Facilita el testing con implementaciones mock")
        print("  • Permite cambiar fuentes de datos fácilmente")
        print("  • Código más mantenible y escalable")
        print()
        print("🏗️  IMPLEMENTACIÓN EN ESTE PROYECTO:")
        print("  • IProductoRepository e ICategoriaRepository (interfaces)")
        print("  • ProductoMemoryRepository (datos en memoria)")
        print("  • ProductoFileRepository (datos en archivos JSON)")
        print("  • MenuService (lógica de negocio)")
        print()
        print("🔄 DEMOSTRACIÓN:")
        print("  Este menú permite cambiar entre repositorios y observar")
        print("  cómo los datos pueden provenir de diferentes fuentes")
        print("  manteniendo la misma interfaz de acceso.")
    
    def ejecutar(self):
        """Ejecuta la aplicación principal"""
        try:
            while True:
                self.mostrar_banner()
                self.mostrar_menu_principal()
                
                opcion = input("👉 Seleccione una opción: ").strip()
                
                if opcion == "0":
                    print("\n👋 ¡Gracias por usar el sistema de cafetería!")
                    print("☕ ¡Que tengas un excelente día!")
                    break
                elif opcion == "1":
                    self.ver_menu_completo()
                elif opcion == "2":
                    self.buscar_productos()
                elif opcion == "3":
                    self.ver_productos_por_categoria()
                elif opcion == "4":
                    self.ver_productos_por_tipo()
                elif opcion == "5":
                    self.filtrar_por_precio()
                elif opcion == "6":
                    self.productos_bajos_calorias()
                elif opcion == "7":
                    self.ver_detalles_producto()
                elif opcion == "8":
                    self.mostrar_estadisticas()
                elif opcion == "9":
                    self.cambiar_repositorio()
                elif opcion == "10":
                    self.mostrar_info_patron()
                else:
                    print("❌ Opción inválida. Por favor, seleccione una opción válida.")
                
                if opcion != "0":
                    input("\n⏸️  Presione Enter para continuar...")
        
        except KeyboardInterrupt:
            print("\n\n👋 Aplicación cerrada por el usuario")
        except Exception as e:
            print(f"\n❌ Error inesperado: {e}")

def main():
    """Función principal"""
    print("🚀 Iniciando Sistema de Menú de Cafetería...")
    print("📋 Implementación del Patrón Repositorio en Python")
    
    app = CafeteriaApp()
    app.ejecutar()

if __name__ == "__main__":
    main()