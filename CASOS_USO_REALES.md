"""
CASOS DE USO REALES DEL PATRÓN REPOSITORIO
=========================================

Este archivo documenta cómo el patrón repositorio se aplica en
sistemas de producción reales con ejemplos concretos.

1. E-COMMERCE (Amazon, MercadoLibre)
===================================

Implementaciones típicas:
- ProductRepository con MySQL (datos principales)
- ProductCacheRepository con Redis (performance) 
- ProductSearchRepository con Elasticsearch (búsquedas)
- ProductImageRepository con AWS S3 (multimedia)

Código ejemplo:
```python
class ProductService:
    def __init__(self, 
                 db_repo: IProductRepository,      # MySQL
                 cache_repo: IProductRepository,   # Redis  
                 search_repo: IProductRepository): # Elasticsearch
        self.db = db_repo
        self.cache = cache_repo
        self.search = search_repo
    
    def get_product(self, id: str) -> Product:
        # Try cache first (fast)
        product = self.cache.get_by_id(id)
        if not product:
            # Fallback to database (reliable)
            product = self.db.get_by_id(id)
            if product:
                # Update cache for next time
                self.cache.save(product)
        return product
```

2. MICROSERVICIOS (Netflix, Uber)
=================================

Cada servicio tiene sus propios repositorios:
- UserService: UserRepository → PostgreSQL
- PaymentService: PaymentRepository → Stripe API
- NotificationService: NotificationRepository → AWS SES
- AnalyticsService: EventRepository → Apache Kafka

Beneficios:
- Cada servicio es independiente
- Pueden usar diferentes tecnologías
- Fallas aisladas (fault isolation)
- Escalado independiente

3. APLICACIONES FINANCIERAS (Bancos)
===================================

Múltiples fuentes de datos por regulaciones:
- TransactionRepository → Base de datos principal
- AuditRepository → Sistema de auditoría separado  
- BackupRepository → Sistema de respaldo offline
- ReportingRepository → Data warehouse para reportes

Código ejemplo:
```python
class TransactionService:
    def process_payment(self, transaction: Transaction):
        # Atomic transaction across multiple repositories
        try:
            self.transaction_repo.save(transaction)      # Main DB
            self.audit_repo.log_transaction(transaction) # Audit trail
            self.backup_repo.replicate(transaction)      # Backup
            self.commit_all()
        except Exception:
            self.rollback_all()
            raise
```

4. APLICACIONES MÓVILES (WhatsApp, Instagram)
============================================

Sincronización entre local y remoto:
- LocalMessageRepository → SQLite (offline capability)
- RemoteMessageRepository → API REST (cloud sync)
- CacheRepository → Memory (performance)

Código ejemplo:
```python
class MessageService:
    def send_message(self, message: Message):
        # Save locally first (offline support)
        self.local_repo.save(message)
        
        try:
            # Try to sync with server
            self.remote_repo.save(message)
            message.synced = True
            self.local_repo.update(message)
        except NetworkError:
            # Will sync later when connection available
            message.pending_sync = True
            self.local_repo.update(message)
```

5. SISTEMAS DE GESTIÓN DE CONTENIDO (WordPress, Drupal)
======================================================

Diferentes tipos de almacenamiento:
- ContentRepository → MySQL (structured data)
- MediaRepository → CDN/S3 (files)  
- CacheRepository → Redis (performance)
- SearchRepository → Elasticsearch (full-text search)

6. APLICACIONES DE STREAMING (Netflix, Spotify)
==============================================

Personalización y escalabilidad:
- UserPreferenceRepository → Cassandra (user data)
- ContentMetadataRepository → MySQL (content info)
- ViewHistoryRepository → Big Data (analytics)
- RecommendationRepository → Machine Learning APIs

7. JUEGOS ONLINE (Fortnite, League of Legends)  
=============================================

Diferentes requisitos de persistencia:
- PlayerStatsRepository → PostgreSQL (persistent)
- GameSessionRepository → Redis (temporary, fast)
- LeaderboardRepository → Redis Sorted Sets (rankings)
- ReplayRepository → Object Storage (large files)

8. SISTEMAS IoT (Tesla, Smart Homes)
===================================

Múltiples protocolos y storages:
- SensorDataRepository → Time Series DB (InfluxDB)
- DeviceConfigRepository → SQLite (local config)
- CloudSyncRepository → MQTT/Cloud APIs
- HistoryRepository → Data Lake (long-term storage)

PATRONES AVANZADOS EN PRODUCCIÓN:
================================

1. REPOSITORY CHAIN PATTERN:
```python
class ChainedRepository(IProductRepository):
    def __init__(self, repositories: List[IProductRepository]):
        self.repositories = repositories
    
    def get_by_id(self, id: str):
        for repo in self.repositories:
            try:
                result = repo.get_by_id(id)
                if result:
                    return result
            except Exception:
                continue  # Try next repository
        return None
```

2. REPOSITORY PROXY PATTERN:
```python
class CachingRepositoryProxy(IProductRepository):
    def __init__(self, target: IProductRepository, cache: ICache):
        self.target = target
        self.cache = cache
    
    def get_by_id(self, id: str):
        # Check cache first
        cached = self.cache.get(f"product:{id}")
        if cached:
            return cached
        
        # Load from target repository
        result = self.target.get_by_id(id)
        if result:
            self.cache.set(f"product:{id}", result, ttl=300)
        return result
```

3. REPOSITORY FACTORY PATTERN:
```python
class RepositoryFactory:
    @staticmethod
    def create_product_repository(env: str) -> IProductRepository:
        if env == "production":
            return DatabaseProductRepository(
                connection_string=os.getenv("DB_URL")
            )
        elif env == "testing":
            return InMemoryProductRepository()
        elif env == "development":
            return FileProductRepository("dev_data.json")
        else:
            raise ValueError(f"Unknown environment: {env}")
```

BENEFICIOS OBSERVADOS EN PRODUCCIÓN:
===================================

✅ MANTENIBILIDAD:
- Cambios en persistencia no afectan lógica de negocio
- Bugs aislados en capas específicas
- Refactoring más seguro

✅ TESTABILIDAD:  
- Unit tests con repositorios mock
- Integration tests con repositorios reales
- Performance tests con repositorios de carga

✅ ESCALABILIDAD:
- Diferentes repositorios para diferentes cargas
- Horizontal scaling por tipo de dato
- Performance tuning per repository

✅ FLEXIBILIDAD:
- Migración gradual entre tecnologías  
- A/B testing de diferentes implementaciones
- Rollback rápido en caso de problemas

ANTIPATRONES A EVITAR:
=====================

❌ LEAKY ABSTRACTIONS:
- Exponer detalles de implementación en interfaces
- Métodos específicos de una tecnología en la interfaz

❌ GOD REPOSITORY:
- Un repositorio que hace demasiadas cosas
- Interfaces con demasiados métodos

❌ ANEMIC REPOSITORY:
- Solo operaciones CRUD básicas
- Sin aprovechar capacidades específicas del storage

❌ TIGHT COUPLING:
- Servicios que conocen implementaciones concretas
- Hard-coded repository creation

MÉTRICAS DE ÉXITO:
=================

Para evaluar si el patrón está bien implementado:

1. ¿Se puede cambiar de base de datos sin modificar servicios?
2. ¿Los unit tests corren sin base de datos real?
3. ¿Se pueden agregar nuevas fuentes de datos fácilmente?  
4. ¿Los diferentes ambientes usan diferentes repositorios transparentemente?
5. ¿La lógica de negocio está completamente separada de la persistencia?

Si la respuesta a todas es SÍ, el patrón repositorio está bien aplicado.
"""