# TechGear

Aplicación web para la gestión de productos tecnológicos, usuarios, imágenes y pedidos. El proyecto utiliza **Django** para la interfaz web, **FastAPI** para la API REST y **MongoDB Atlas como única base de datos persistente**.

<p align="center">
  <a href="https://tech-gear-kappa.vercel.app/">Sitio web anterior (Vercel)</a> ·
  <a href="https://techgear-yxm3.onrender.com/">API (URL de despliegue anterior)</a> ·
  <a href="https://techgear-yxm3.onrender.com/docs">Swagger (URL de despliegue anterior)</a>
</p>

> **Nota sobre el despliegue:** la versión incluida en este repositorio es una aplicación Django renderizada en servidor. Para desplegarla correctamente, se recomienda alojar **Django y FastAPI en Render**. Vercel está orientado principalmente a frontend estático y funciones serverless; no es el destino recomendado para este servidor Django tradicional. Al crear el nuevo servicio web de Render, utiliza la URL que Render asigne y actualiza `API_URL` en el servicio web.

## Tabla de contenido

- [1. Descripción](#1-descripción)
- [2. Funcionalidades](#2-funcionalidades)
- [3. Tecnologías](#3-tecnologías)
- [4. Arquitectura y base de datos](#4-arquitectura-y-base-de-datos)
- [5. Estructura](#5-estructura-del-proyecto)
- [6. Requisitos](#6-requisitos)
- [7. Configuración local](#7-configuración-local)
- [8. Variables de entorno](#8-variables-de-entorno)
- [9. Ejecución local](#9-ejecución-local)
- [10. Endpoints](#10-endpoints-principales)
- [11. Despliegue en Render](#11-despliegue-en-render)
- [12. Solución de problemas](#12-solución-de-problemas)
- [13. Git y .gitignore](#13-git-y-gitignore)

## 1. Descripción

TechGear es una tienda/portal de tecnología que permite consultar productos y realizar operaciones administrativas y de compra. Django presenta las páginas y consume la API por medio de solicitudes HTTP desde el servidor. FastAPI valida las solicitudes, aplica las reglas de negocio y lee o escribe los datos en MongoDB Atlas.

## 2. Funcionalidades

- Registro de usuarios e inicio/cierre de sesión.
- Autenticación mediante JWT y contraseñas almacenadas con hash.
- Roles de cliente y administrador.
- Consulta, creación, edición y eliminación de productos.
- Carga y consulta de imágenes.
- Creación y consulta de pedidos.
- Panel de gestión y catálogo web.

## 3. Tecnologías

| Tecnología | Uso |
|---|---|
| Python | Lenguaje del proyecto |
| Django | Aplicación web y plantillas HTML |
| FastAPI | API REST y lógica de negocio |
| MongoDB Atlas | Única base de datos persistente |
| Motor / PyMongo | Conexión asíncrona y operaciones MongoDB |
| Pydantic | Validación de datos de la API |
| JWT | Autenticación entre la web y la API |
| HTML, CSS y JavaScript | Interfaz y comportamiento del sitio |
| Pillow | Procesamiento de imágenes |
| Render | Despliegue recomendado de API y web |
| Git / GitHub | Control de versiones |

## 4. Arquitectura y base de datos

```text
Navegador
   |
   v
Django (interfaz web)
   |  solicitudes HTTP + token JWT
   v
FastAPI (API REST)
   |
   v
MongoDB Atlas (techgear_db)
```

**MongoDB Atlas es la única base de datos persistente del sistema.** Los usuarios, productos, imágenes y pedidos se gestionan desde FastAPI y se almacenan en colecciones de MongoDB. Django no guarda esos datos ni utiliza SQLite: mantiene el token y los datos mínimos de sesión en una cookie firmada. La configuración de Django usa un backend de base de datos desactivado (`dummy`) para evitar crear accidentalmente una segunda base de datos.

Colecciones utilizadas por la API:

| Colección | Información |
|---|---|
| `users` | Usuarios, correo, contraseña cifrada mediante hash y rol |
| `products` | Productos del catálogo |
| `images` | Imágenes almacenadas por la API |
| `orders` | Pedidos y sus elementos |

La base de datos se llama `techgear_db`. La URI se configura en `MONGO_URI` dentro del entorno de FastAPI.

## 5. Estructura del proyecto

```text
TechGear/
├── techgear_api/
│   ├── db/
│   │   └── database.py       # Conexión única con MongoDB Atlas
│   ├── models/
│   │   └── schemas.py        # Esquemas y validaciones Pydantic
│   ├── main.py               # Rutas, autenticación y lógica API
│   ├── requirements.txt
│   └── .env.example
├── techgear_web/
│   ├── store/
│   │   ├── templates/        # Plantillas HTML
│   │   ├── static/           # CSS, JavaScript e imágenes
│   │   └── views.py          # Vistas que consumen FastAPI
│   ├── techgear_web/
│   │   └── settings.py       # Configuración de Django
│   ├── requirements.txt
│   └── .env.example
├── manage.py                 # Comandos Django desde la raíz
├── render.yaml               # Blueprint opcional de Render
├── .gitignore
└── README.md
```

## 6. Requisitos

- Python compatible con las versiones indicadas en los `requirements.txt`.
- Git.
- Cuenta de MongoDB Atlas.
- Cuenta de Render para el despliegue.
- Visual Studio Code (opcional).

## 7. Configuración local

### 7.1 Clonar el repositorio

```bash
git clone https://github.com/joseismael25/TechGear.git
cd TechGear
```

### 7.2 Configurar MongoDB Atlas

1. En MongoDB Atlas crea un proyecto y un clúster.
2. En **Database Access**, crea un usuario de base de datos y guarda su contraseña.
3. En **Network Access**, autoriza la IP desde la que te conectarás durante las pruebas. Para un despliegue en Render, configura el acceso de red siguiendo la política que elijas; `0.0.0.0/0` permite conexiones desde cualquier IP y debe usarse entendiendo ese riesgo.
4. En **Connect > Drivers**, copia la URI `mongodb+srv://...`.
5. En la URI utiliza la base de datos `techgear_db`. Si la contraseña contiene caracteres especiales, codifícala para URL antes de insertarla.

### 7.3 Preparar FastAPI

Desde la raíz del proyecto:

```powershell
cd techgear_api
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Abre `techgear_api/.env` y reemplaza `MONGO_URI`, `SECRET_KEY`, `ADMIN_EMAILS` y `PUBLIC_API_URL` por tus valores. No uses literalmente los valores de ejemplo.

### 7.4 Preparar Django

En una segunda terminal, desde la raíz del proyecto:

```powershell
cd techgear_web
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Edita `techgear_web/.env`: `API_URL` debe apuntar a FastAPI. En local es `http://127.0.0.1:8000`. Cambia `DJANGO_SECRET_KEY` por una clave aleatoria propia.

> No ejecutes `python manage.py migrate`: Django no utiliza SQLite ni guarda modelos persistentes. La información de la aplicación vive en MongoDB Atlas.

## 8. Variables de entorno

### FastAPI (servicio API en Render)

| Variable | Obligatoria | Descripción |
|---|---:|---|
| `MONGO_URI` | Sí | URI de conexión de MongoDB Atlas |
| `SECRET_KEY` | Sí | Clave privada para firmar JWT |
| `ADMIN_EMAILS` | No | Correos que reciben rol administrador, separados por coma |
| `PUBLIC_API_URL` | Recomendado | URL pública de FastAPI para construir URLs de imágenes |
| `CORS_ORIGINS` | Solo si aplica | Orígenes web autorizados si un navegador consume la API directamente |

### Django (servicio web en Render)

| Variable | Obligatoria | Descripción |
|---|---:|---|
| `API_URL` | Sí | URL pública del servicio FastAPI, sin `/` final |
| `DJANGO_SECRET_KEY` | Sí | Clave privada de Django, diferente de la clave JWT |
| `DJANGO_DEBUG` | Sí en producción | Debe ser `False` |
| `DJANGO_ALLOWED_HOSTS` | Sí | Host del servicio web de Render, sin `https://` |
| `DJANGO_SECURE_COOKIES` | Sí en producción | `True` cuando el sitio funciona con HTTPS |

Los archivos `.env` reales están excluidos de Git. Solo se suben los archivos `.env.example`, que no contienen credenciales.

## 9. Ejecución local

Abre dos terminales.

**Terminal 1 — API:**

```powershell
cd techgear_api
.venv\Scripts\Activate.ps1
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

- API: http://127.0.0.1:8000/
- Estado y conexión con Atlas: http://127.0.0.1:8000/health
- Documentación Swagger: http://127.0.0.1:8000/docs

**Terminal 2 — web Django:**

```powershell
cd techgear_web
.venv\Scripts\Activate.ps1
python manage.py runserver 8001
```

- Aplicación web: http://127.0.0.1:8001/

No es necesario ejecutar migraciones de Django.

## 10. Endpoints principales

| Método | Endpoint | Función | Autenticación |
|---|---|---|---|
| GET | `/` | Información básica de la API | No |
| GET | `/health` | Comprueba conexión con MongoDB Atlas | No |
| POST | `/users` | Registrar usuario | No |
| POST | `/auth/login` | Iniciar sesión y obtener JWT | No |
| GET | `/users/me` | Consultar perfil actual | JWT |
| GET | `/users` | Listar usuarios | Administrador |
| GET | `/products` | Listar productos | No |
| GET | `/products/{id}` | Consultar producto | No |
| POST | `/products` | Crear producto | Administrador |
| PUT | `/products/{id}` | Actualizar producto | Administrador |
| DELETE | `/products/{id}` | Eliminar producto | Administrador |
| POST | `/images` | Cargar imagen | Según endpoint |
| GET | `/images/{image_id}` | Consultar imagen | No |
| POST | `/orders` | Crear pedido | JWT |
| GET | `/orders` | Consultar pedidos | JWT |

La lista completa y los esquemas de cada endpoint están disponibles en `/docs`.

## 11. Despliegue en Render

Se recomienda crear **dos Web Services** en Render desde el mismo repositorio GitHub. El archivo `render.yaml` incluido sirve como guía/Blueprint, pero las variables secretas y las URL asignadas por Render deben completarse en el panel.

### 11.1 Desplegar FastAPI

1. En Render selecciona **New > Web Service** y conecta el repositorio `TechGear`.
2. Nombre sugerido: `techgear-api`.
3. Root Directory: `techgear_api`.
4. Build Command: `pip install -r requirements.txt`.
5. Start Command: `uvicorn main:app --host 0.0.0.0 --port $PORT`.
6. En **Environment** agrega:
   - `MONGO_URI`: URI de MongoDB Atlas con la base `techgear_db`.
   - `SECRET_KEY`: una clave aleatoria larga y privada.
   - `ADMIN_EMAILS`: correo(s) administrador(es), separados por coma.
   - `PUBLIC_API_URL`: URL HTTPS que Render asignó a este servicio.
7. En **Health Check Path** coloca `/health`.
8. Guarda y espera a que el deploy termine.
9. Abre `https://TU-API.onrender.com/health`. Debe responder `status: ok` y `database: connected`.

### 11.2 Desplegar Django

1. Crea otro **Web Service** con el mismo repositorio.
2. Nombre sugerido: `techgear-web`.
3. Root Directory: déjalo vacío (raíz del repositorio).
4. Build Command: `pip install -r techgear_web/requirements.txt && python manage.py collectstatic --noinput`.
5. Start Command: `gunicorn techgear_web.wsgi:application --chdir techgear_web --bind 0.0.0.0:$PORT`.
6. En **Environment** agrega:
   - `API_URL`: URL HTTPS completa del servicio API, por ejemplo `https://techgear-api.onrender.com` (usa tu URL real).
   - `DJANGO_SECRET_KEY`: una clave distinta de `SECRET_KEY`.
   - `DJANGO_DEBUG`: `False`.
   - `DJANGO_ALLOWED_HOSTS`: dominio asignado por Render, sin protocolo, por ejemplo `techgear-web.onrender.com`.
   - `DJANGO_SECURE_COOKIES`: `True`.
7. Guarda y espera el despliegue.
8. Abre el dominio del servicio web. Ese será el nuevo enlace público de TechGear.

### 11.3 ¿Qué pasa con Vercel?

El código entregado contiene Django con plantillas y vistas de servidor, no una aplicación frontend independiente lista para Vercel. Por eso el despliegue web recomendado pasa a Render. Puedes conservar el proyecto de Vercel mientras verificas el nuevo sitio, pero no configures Vercel como si fuera el backend Django de este repositorio.

### 11.4 Orden para actualizar las URL

1. Despliega primero la API y verifica `/health`.
2. Copia la URL real de la API en `API_URL` del servicio Django.
3. Configura `PUBLIC_API_URL` en la API con la URL real de la API.
4. Despliega Django y prueba catálogo, registro, inicio de sesión y pedidos.
5. Actualiza los enlaces de este README con las nuevas URL reales.

## 12. Solución de problemas

| Síntoma | Qué revisar |
|---|---|
| `/health` responde 503 | `MONGO_URI`, contraseña, usuario de Atlas y Network Access |
| La API arranca pero falla el registro | Logs de Render, conexión Atlas, validación del formulario y colección `users` |
| Inicio de sesión responde 401 | Correo/contraseña; el usuario debe existir en la misma base Atlas |
| La web dice que no conecta con la API | `API_URL` en el servicio Django y estado del servicio FastAPI |
| Error de host en Django | `DJANGO_ALLOWED_HOSTS` debe contener el host real del servicio web |
| No cargan los estilos | Verifica que `collectstatic` termine correctamente y que WhiteNoise esté instalado |
| JWT no funciona | `SECRET_KEY` debe existir en FastAPI y mantenerse estable entre despliegues |

**Importante:** no publiques capturas que muestren `MONGO_URI`, contraseñas o claves secretas. Si cambias la contraseña del usuario de Atlas, actualiza también `MONGO_URI` en el servicio API de Render y vuelve a desplegar.

## 13. Git y .gitignore

El `.gitignore` de la raíz evita subir:

- Archivos `.env` y configuraciones privadas (mantiene permitidos los `.env.example`).
- Entornos virtuales y caché de Python.
- Bases SQLite locales y archivos generados de Django.
- Cachés y reportes de pruebas.
- Carpetas de compilación, dependencias locales y archivos del editor/sistema.

Si un `.env` ya fue agregado a Git anteriormente, `.gitignore` no lo elimina del seguimiento automáticamente. Para dejar de rastrearlo, ejecuta desde la raíz:

```bash
git rm --cached techgear_api/.env techgear_web/.env
git add .gitignore techgear_api/.env.example techgear_web/.env.example
git commit -m "chore: proteger variables de entorno"
```

Comandos habituales:

```bash
git status
git add .
git commit -m "mensaje del cambio"
git push origin main
```

## Información del proyecto

- Nombre: TechGear
- Aplicación web: Django
- API: FastAPI
- Base de datos única: MongoDB Atlas (`techgear_db`)
- Repositorio: https://github.com/joseismael25/TechGear
