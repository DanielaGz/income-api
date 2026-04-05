# Income API

API backend para gestión de presupuesto personal con arquitectura hexagonal.

## 📋 Descripción

Income API es un backend robusto diseñado para servir como base de un dashboard de presupuesto. Implementa una arquitectura hexagonal que permite flexibilidad en el cambio de bases de datos y mantiene un código limpio y escalable.

## ✨ Características

- **Gestión de Usuarios** - CRUD completo con autenticación por email único
- **Gestión de Transacciones** - Control de ingresos, gastos y ahorros
- **Gestión de Categorías** - Organización por tipo y grupo
- **Arquitectura Hexagonal** - Fácil migración entre bases de datos
- **Validación Robusta** - Validación de datos con Pydantic
- **Seguridad** - Contraseñas hasheadas con bcrypt
- **Documentación Automática** - Swagger UI y ReDoc integrados

## 🛠️ Stack Tecnológico

- **Framework**: FastAPI 0.115.0
- **Base de Datos**: MongoDB (con Motor para operaciones asíncronas)
- **Validación**: Pydantic 2.10.0
- **Seguridad**: bcrypt 4.1.3
- **Servidor**: Uvicorn 0.32.0
- **Python**: 3.11+

## 🚀 Instalación

### Prerrequisitos

- Python 3.11 o superior
- MongoDB (local o MongoDB Atlas)
- pip

### Pasos de instalación

1. **Clonar el repositorio**
```bash
git clone <repository-url>
cd Income-api
```

2. **Crear entorno virtual**
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

3. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

4. **Configurar variables de entorno**

Crear archivo `.env` en la raíz del proyecto:
```env
MONGODB_URL=mongodb+srv://usuario:password@cluster.mongodb.net/
DATABASE_NAME=income_api
```

## 🎯 Uso

### Iniciar el servidor

**Opción 1: Con uvicorn**
```bash
uvicorn app.main:app --reload --reload-dir app
```

**Opción 2: Con script Python**
```bash
python run.py
```

El servidor estará disponible en: `http://127.0.0.1:8000`

### Documentación de la API

- **Swagger UI**: http://127.0.0.1:8000/docs
- **ReDoc**: http://127.0.0.1:8000/redoc
- **OpenAPI JSON**: http://127.0.0.1:8000/openapi.json

## 📁 Estructura del Proyecto

```
Income-api/
├── app/
│   ├── main.py                      # Punto de entrada de la aplicación
│   ├── core/
│   │   ├── database.py              # Configuración de MongoDB
│   │   ├── dependencies.py          # Inyección de dependencias
│   │   ├── exceptions.py            # Excepciones personalizadas
│   │   ├── security.py              # Utilidades de seguridad (bcrypt)
│   │   └── repositories/
│   │       ├── base.py              # Interfaz base del repositorio
│   │       └── mongodb/             # Implementaciones MongoDB
│   │           ├── user_repository.py
│   │           ├── transaction_repository.py
│   │           └── category_repository.py
│   ├── schemas/                     # Modelos Pydantic
│   │   ├── user.py
│   │   ├── transaction.py
│   │   └── category.py
│   ├── services/                    # Lógica de negocio
│   │   ├── user_service.py
│   │   ├── transaction_service.py
│   │   └── category_service.py
│   └── routes/                      # Endpoints de la API
│       ├── users.py
│       ├── transactions.py
│       └── categories.py
├── openspec/                        # Especificaciones del proyecto
│   ├── config.yaml
│   ├── specs/
│   └── changes/
├── .env                             # Variables de entorno (no incluido en git)
├── .gitignore
├── requirements.txt                 # Dependencias
├── run.py                          # Script de inicio
└── README.md
```

## 🔌 API Endpoints

### Usuarios (`/users`)

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| POST | `/users/` | Crear nuevo usuario |
| GET | `/users/` | Listar todos los usuarios |
| GET | `/users/{id}` | Obtener usuario por ID |
| PUT | `/users/{id}` | Actualizar usuario |
| DELETE | `/users/{id}` | Eliminar usuario |

**Ejemplo de creación:**
```json
POST /users/
{
  "name": "Daniela Guzman",
  "email": "daniela@email.com",
  "password": "securePassword123",
  "currency": "COP"
}
```

### Transacciones (`/transactions`)

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| POST | `/transactions/` | Crear nueva transacción |
| GET | `/transactions/` | Listar transacciones (con filtros opcionales) |
| GET | `/transactions/{id}` | Obtener transacción por ID |
| PUT | `/transactions/{id}` | Actualizar transacción |
| DELETE | `/transactions/{id}` | Eliminar transacción |

**Filtros disponibles:**
- `?user_id={id}` - Filtrar por usuario
- `?type={income|expense|saving}` - Filtrar por tipo

**Ejemplo:**
```json
POST /transactions/
{
  "user_id": "507f1f77bcf86cd799439011",
  "type": "income",
  "category": "salary",
  "amount": 1500000,
  "description": "Salario marzo",
  "date": "2026-03-01T00:00:00Z"
}
```

### Categorías (`/categories`)

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| POST | `/categories/` | Crear nueva categoría |
| GET | `/categories/` | Listar categorías (con filtros opcionales) |
| GET | `/categories/{id}` | Obtener categoría por ID |
| PUT | `/categories/{id}` | Actualizar categoría |
| DELETE | `/categories/{id}` | Eliminar categoría |

**Filtros disponibles:**
- `?type={income|expense|saving}` - Filtrar por tipo
- `?group={needs|wants|savings}` - Filtrar por grupo

**Ejemplo:**
```json
POST /categories/
{
  "name": "Comida",
  "type": "expense",
  "group": "needs",
  "icon": "🍔"
}
```

## 🏗️ Arquitectura

### Patrón Hexagonal

El proyecto implementa arquitectura hexagonal (ports & adapters) que separa:

- **Dominio**: Lógica de negocio (services)
- **Puertos**: Interfaces (base repositories)
- **Adaptadores**: Implementaciones concretas (MongoDB repositories)
- **API**: Controladores (routes)

Esta arquitectura permite:
- ✅ Fácil cambio de base de datos
- ✅ Testabilidad mejorada
- ✅ Separación de responsabilidades
- ✅ Código más mantenible

### Colecciones MongoDB

#### Users
```javascript
{
  "_id": ObjectId,
  "name": "Daniela Guzman",
  "email": "daniela@email.com",  // Índice único
  "password": "$2b$12$...",        // Hasheada con bcrypt
  "currency": "COP",
  "created_at": ISODate,
  "updated_at": ISODate
}
```

#### Transactions
```javascript
{
  "_id": ObjectId,
  "user_id": ObjectId,
  "type": "income",              // income | expense | saving
  "category": "needs",
  "amount": 1500000,
  "description": "Salario marzo",
  "date": ISODate,
  "created_at": ISODate
}
```

#### Categories
```javascript
{
  "_id": ObjectId,
  "name": "Comida",
  "type": "expense",             // income | expense | saving
  "group": "needs",              // needs | wants | savings
  "icon": "🍔"
}
```

## 🔒 Seguridad

- **Contraseñas**: Hasheadas con bcrypt antes de almacenarlas
- **Emails únicos**: Índice único en MongoDB + validación en aplicación
- **Validación**: Pydantic valida todos los datos de entrada
- **CORS**: Configurable para producción (actualmente abierto para desarrollo)

## 🧪 Testing

```bash
# Ejecutar tests (cuando estén implementados)
pytest
```

## 📝 Notas de Desarrollo

### Limitaciones Actuales

- No hay autenticación JWT (próxima implementación)
- No hay paginación en los listados
- No hay soft deletes
- No hay rate limiting

### Próximas Mejoras

- [ ] Implementar JWT authentication
- [ ] Agregar paginación
- [ ] Implementar tests unitarios e integración
- [ ] Agregar Docker support
- [ ] Implementar caché con Redis
- [ ] Agregar logging estructurado

## 📄 Licencia

Este proyecto es privado y de uso interno.

## 👥 Autor

**Daniela Guzman**

---

**Versión**: 1.0.0  
**Última actualización**: Abril 2026
