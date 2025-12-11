# Copilot Instructions: Django Bus Terminal

## Project Overview
A Django REST Framework application managing a bus terminal system with routes, drivers, buses, and schedules. The project uses DRF viewsets for API endpoints and SQLite (dev) or PostgreSQL (production) via Docker.

## Architecture

### Core Components
- **buses/models.py**: Four interconnected models - `Driver`, `Route`, `Bus` (FK to Driver+Route), and `Schedule` (FK to Bus)
- **buses/views.py**: ModelViewSets for CRUD operations on all models; `index` view renders buses with related driver/route data
- **buses/serializers.py**: Read-only nested serializers for nested relationships (BusSerializer includes DriverSerializer and RouteSerializer)
- **terminal/settings.py**: Central config - conditionally uses PostgreSQL if `POSTGRES_DB` env var exists, else SQLite

### Data Flow
1. **API Routes** (`buses/urls.py`): DRF DefaultRouter auto-generates endpoints at `/api/{model-name}/`
2. **URL Routing** (`terminal/urls.py`): Includes buses.urls twice - once under `/api/` and once at root for the index view
3. **Serialization**: Related objects (driver, ruta) in BusSerializer are read-only; nested representation loaded via `select_related('driver','ruta')`
4. **Rendering**: HTML template at `buses/templates/buses/index.html` displays bus list with related data

## Development Workflow

### Local Setup (SQLite)
```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
Access: http://localhost:8000/

### Docker Setup (PostgreSQL)
```bash
cp .env.example .env  # Adjust POSTGRES_* variables if needed
docker-compose up
```
Services: Web on 8000, PostgreSQL on 5432. Migrations run automatically.

### Key Commands
- `python manage.py makemigrations` - Create migration files for model changes
- `python manage.py migrate` - Apply migrations to database
- `python manage.py createsuperuser` - Create admin account
- `python manage.py shell` - Interactive Django shell

## Code Patterns & Conventions

### Model Design
- Models use Spanish field names (`licencia`, `placa`, `ruta`, `duracion_min`, `fecha_salida`)
- Use `__str__()` methods for readable admin display (e.g., `Bus` shows placa)
- Foreign keys use `null=True, blank=True, on_delete=models.SET_NULL` for optional relationships
- `Schedule` orders results by `fecha_salida` via Meta.ordering

### Serializer Patterns
- Read-only nested serializers prevent circular references and allow deep object representation
- Use `fields='__all__'` shorthand in ModelSerializer Meta classes
- Nested objects (driver, ruta) in BusSerializer are expanded in API responses

### ViewSet Conventions
- Use standard ModelViewSets for straightforward CRUD - no custom permission classes yet
- Use `select_related()` in template views to prevent N+1 queries (example: `Bus.objects.select_related('driver','ruta')`)

### Environment Configuration
- Settings loads `.env` via `python-dotenv`
- **Development**: Defaults to SQLite, `DEBUG=True`, `SECRET_KEY='dev-secret'`
- **Production**: Requires env vars: `SECRET_KEY`, `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_HOST`
- `ALLOWED_HOSTS` hardcoded to `["127.0.0.1", "localhost"]` - update in settings.py for production domains

## Common Tasks

### Adding a New Model Endpoint
1. Create model in `buses/models.py` with `__str__()`
2. Create serializer in `buses/serializers.py` (inherit ModelSerializer, set Meta.fields)
3. Create viewset in `buses/views.py` (inherit ModelViewSet)
4. Register in router in `buses/urls.py`: `router.register(r'model-name', views.ModelViewSet)`
5. Run `python manage.py makemigrations && python manage.py migrate`

### Modifying Existing Models
- Update field definitions in `buses/models.py`
- Run `makemigrations` to generate migration, then `migrate` to apply
- Update corresponding serializer if field names or types change
- DRF automatically reflects changes in API responses

### Debugging API Issues
- Check `/api/` endpoint for DRF browsable API - shows response structure and available endpoints
- Verify serializers use correct field names (match model field names exactly)
- Use `print()` statements in viewsets or middleware to trace request flow
- Check Django logs in console for database errors, validation issues

## Dependencies & External Services
- **djangorestframework**: Auto-generates REST endpoints from viewsets
- **psycopg2-binary**: PostgreSQL adapter (required for Docker PostgreSQL)
- **gunicorn**: Production WSGI server (configured in Dockerfile)
- **python-dotenv**: Environment variable management
- **PostgreSQL 15** (Docker): Optional database backend; SQLite is default for development

## Important Notes
- No authentication/permissions implemented yet - all API endpoints are public
- Static files configured but not collected locally (set `STATIC_ROOT = BASE_DIR / 'staticfiles'`)
- CSRF middleware enabled - POST/PUT/DELETE requests require CSRF token from HTML forms
- Docker-Compose sets `DEBUG=1` explicitly - override in `.env` for production
