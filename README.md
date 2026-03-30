# vemo-test

Base de proyecto Django preparada para una prueba de live coding.

## Requisitos

- Python 3.9+

## Setup rapido

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

## MySQL

El proyecto usa MySQL cuando `MYSQL_DATABASE` esta presente en `.env`.

```bash
mysql -u root -p -e "CREATE DATABASE vemo_test CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
python manage.py migrate
```

Si queres forzar SQLite para pruebas locales o tests:

```bash
USE_SQLITE=True python manage.py test
```

## Docker

Para levantar Django y MySQL juntos con Docker:

```bash
cp .env.example .env
docker compose up --build
```

La app queda en `http://localhost:8000` y Django se conecta al servicio `db` del compose.

Variables importantes del `.env` para este escenario:

```bash
MYSQL_DATABASE=vemo_test
MYSQL_USER=vemo
MYSQL_PASSWORD=vemo
MYSQL_HOST=db
MYSQL_PORT=3306
```

Si queres bajar todo:

```bash
docker compose down
```

Si queres borrar tambien el volumen de MySQL:

```bash
docker compose down -v
```

## Swagger

Con la app levantada, la documentacion interactiva queda en:

- `/api/docs/`
- `/api/schema/`

## Endpoints iniciales

- `/` devuelve un JSON simple para verificar que el proyecto levanto.
- `/health/` devuelve un healthcheck basico.
- `/api/tasks/` expone el CRUD de tareas con Django REST Framework.
- `/api/docs/` expone Swagger UI.
- `/api/schema/` expone el schema OpenAPI.
- `/admin/` deja disponible el panel de Django.

## Comandos utiles para la entrevista

```bash
source .venv/bin/activate
python manage.py test
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_demo_user
python manage.py seed_operations --count 20 --clear
```

En desarrollo, los emails de operaciones creadas salen por consola usando el backend de email de Django.

Login publico de prueba:

```bash
POST /public/auth/login/
{
  "email": "demo@example.com",
  "password": "demo1234"
}
```

## Notas

- Se usa SQLite para evitar configuracion extra.
- `config/settings.py` usa MySQL por variables de entorno y cae a SQLite para tests o si no definis `MYSQL_DATABASE`.
- El app inicial es `core`.
- El CRUD de tareas esta organizado con `services`, `serializers` y `ModelViewSet`.
