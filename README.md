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

## Endpoints iniciales

- `/` devuelve un JSON simple para verificar que el proyecto levanto.
- `/health/` devuelve un healthcheck basico.
- `/api/tasks/` expone listado y creacion de tareas.
- `/api/tasks/<id>/` expone detalle, actualizacion y borrado.
- `/admin/` deja disponible el panel de Django.

## Comandos utiles para la entrevista

```bash
source .venv/bin/activate
python manage.py test
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

## Notas

- Se usa SQLite para evitar configuracion extra.
- `config/settings.py` usa MySQL por variables de entorno y cae a SQLite para tests o si no definis `MYSQL_DATABASE`.
- El app inicial es `core`.
