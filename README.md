 <div align="center">

# TECHGEAR

### Tecnología, catálogo y gestión en un solo lugar.

Plataforma web para consultar productos tecnológicos y gestionar usuarios, inventario e información de pedidos.

[**VER APLICACIÓN WEB**](https://tech-gear-kappa.vercel.app/) · [**DOCUMENTACIÓN API**](https://techgear-yxm3.onrender.com/docs)

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB_Atlas-47A248?style=for-the-badge&logo=mongodb&logoColor=white)
![Render](https://img.shields.io/badge/Render-000000?style=for-the-badge&logo=render&logoColor=white)

</div>

---

## 01. Sobre el proyecto

**TechGear** es una plataforma web orientada a la gestión de una tienda de productos tecnológicos. Su arquitectura separa la interfaz web de la lógica del backend para facilitar el mantenimiento, la organización y la evolución del sistema.

El proyecto integra tres componentes principales:

- **Django:** administra la interfaz web, las vistas y la navegación.
- **FastAPI:** proporciona los servicios REST, procesa solicitudes y gestiona las operaciones del sistema.
- **MongoDB Atlas:** almacena la información de usuarios, productos, imágenes y pedidos.

## 02. Funcionalidades principales

| Módulo | Descripción |
|:--|:--|
| 👤 Usuarios | Registro, inicio de sesión y consulta de información del usuario. |
| 🛍️ Productos | Consulta del catálogo y administración de productos. |
| 🖼️ Imágenes | Carga y consulta de imágenes de productos. |
| 📦 Pedidos | Registro y consulta de pedidos. |
| 🔐 Seguridad | Autenticación mediante JWT y control de permisos. |
| ⚙️ Administración | Gestión de operaciones restringidas a administradores. |

## 03. Arquitectura del sistema

TechGear utiliza una arquitectura dividida en dos aplicaciones que trabajan conjuntamente.

```mermaid
flowchart TD
    A["USUARIO"] --> B["APLICACIÓN WEB<br/>DJANGO"]
    B --> C["API REST<br/>FASTAPI"]
    C --> D[("MONGODB ATLAS")]
    
    style A fill:#172554,color:#fff
    style B fill:#1e40af,color:#fff
    style C fill:#0f766e,color:#fff
    style D fill:#166534,color:#fff
```

### Base de datos

El almacenamiento principal de TechGear se realiza mediante **MongoDB Atlas**, utilizando una base de datos independiente llamada `techgear_db`.

| Colección | Información almacenada |
|:--|:--|
| `users` | Usuarios, correos, contraseñas protegidas y roles. |
| `products` | Información de los productos. |
| `product_images` | Imágenes asociadas a los productos. |
| `orders` | Información de los pedidos. |

La API FastAPI es responsable de las operaciones sobre MongoDB. Django consume los servicios de la API y mantiene la sesión web mediante cookies firmadas.

## 04. Tecnologías utilizadas

| Tecnología | Implementación |
|:--|:--|
| Python | Lenguaje principal del proyecto. |
| Django | Desarrollo de la aplicación web. |
| FastAPI | Desarrollo de la API REST. |
| MongoDB Atlas | Base de datos NoSQL en la nube. |
| Motor / PyMongo | Conexión y operaciones con MongoDB. |
| Pydantic | Validación de información. |
| JWT | Autenticación y autorización. |
| HTML5 | Estructura de las páginas. |
| CSS3 | Diseño y presentación visual. |
| JavaScript | Interactividad del sitio. |
| Pillow | Procesamiento de imágenes. |
| Git | Control de versiones. |
| GitHub | Administración del repositorio. |
| Render | Despliegue del backend. |
| Vercel | Despliegue web publicado. |

## 05. Estructura del proyecto

```text
TechGear/
│
├── techgear_api/
│   ├── db/
│   │   └── database.py
│   │
│   ├── models/
│   │   └── schemas.py
│   │
│   ├── main.py
│   ├── requirements.txt
│   └── .env.example
│
├── techgear_web/
│   ├── store/
│   │   ├── templates/
│   │   ├── static/
│   │   ├── views.py
│   │   ├── urls.py
│   │   └── models.py
│   │
│   ├── techgear_web/
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── asgi.py
│   │   └── wsgi.py
│   │
│   ├── manage.py
│   ├── requirements.txt
│   └── .env.example
│
├── manage.py
├── .gitignore
└── README.md
```

### Descripción de los directorios

- `techgear_api/`: contiene el backend y los servicios REST.
- `db/`: administra la conexión con MongoDB Atlas.
- `models/`: contiene los esquemas de validación.
- `techgear_web/`: contiene la aplicación desarrollada con Django.
- `store/`: administra las funcionalidades de la tienda.
- `templates/`: almacena las plantillas HTML.
- `static/`: contiene archivos CSS, JavaScript e imágenes.

## 06. Instalación y configuración

### Requisitos previos

Antes de ejecutar el proyecto necesitas:

- Python.
- Git.
- Visual Studio Code (recomendado).
- Una cuenta de MongoDB Atlas.

### 1. Clonar el repositorio

```bash
git clone https://github.com/joseismael25/TechGear.git
cd TechGear
```

### 2. Configurar FastAPI

Desde la carpeta raíz:

```powershell
cd techgear_api
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Configura el archivo `.env`:

```env
MONGO_URI=tu_uri_de_mongodb_atlas
SECRET_KEY=tu_clave_secreta
ADMIN_EMAILS=correo_administrador
PUBLIC_API_URL=http://127.0.0.1:8000
CORS_ORIGINS=http://127.0.0.1:8001
```

### 3. Configurar Django

Abre una segunda terminal desde la carpeta raíz:

```powershell
cd techgear_web
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Configura las variables:

```env
API_URL=http://127.0.0.1:8000
DJANGO_SECRET_KEY=tu_clave_secreta
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
DJANGO_SECURE_COOKIES=False
```

> **Importante:** reemplaza los valores de ejemplo por tus propias configuraciones. Nunca publiques contraseñas, URI de MongoDB ni claves secretas en GitHub.

## 07. Ejecución del proyecto

Para ejecutar TechGear localmente necesitas dos terminales.

### Terminal 1 — API FastAPI

Desde `techgear_api`:

```powershell
.venv\Scripts\Activate.ps1
uvicorn main:app --reload
```

La API estará disponible en:

- API: http://127.0.0.1:8000/
- Documentación: http://127.0.0.1:8000/docs

### Terminal 2 — Aplicación Django

Desde `techgear_web`:

```powershell
.venv\Scripts\Activate.ps1
python manage.py runserver 8001
```

La aplicación web estará disponible en:

http://127.0.0.1:8001/

## 08. Endpoints de la API

La API REST permite administrar las diferentes operaciones de TechGear.

| Método | Endpoint | Funcionalidad |
|:--:|:--|:--|
| GET | `/` | Información general de la API. |
| GET | `/health` | Comprobación del servicio y la base de datos. |
| POST | `/users` | Registro de usuarios. |
| POST | `/auth/login` | Inicio de sesión. |
| GET | `/users/me` | Consultar usuario autenticado. |
| GET | `/users` | Consultar usuarios. |
| POST | `/products` | Registrar productos. |
| GET | `/products` | Consultar productos. |
| GET | `/products/{id}` | Consultar un producto. |
| PUT | `/products/{id}` | Actualizar productos. |
| DELETE | `/products/{id}` | Eliminar productos. |
| POST | `/images` | Cargar imágenes. |
| GET | `/images/{image_id}` | Consultar imágenes. |
| POST | `/orders` | Registrar pedidos. |
| GET | `/orders` | Consultar pedidos. |

Para conocer los parámetros, esquemas y respuestas de cada endpoint, consulta Swagger:

[**Abrir documentación interactiva de la API**](https://techgear-yxm3.onrender.com/docs)

## 09. Despliegue

El proyecto utiliza servicios de alojamiento independientes para publicar sus componentes.

| Servicio | Plataforma | Dirección |
|:--|:--|:--|
| Aplicación web | Vercel | [TechGear](https://tech-gear-kappa.vercel.app/) |
| Backend API | Render | [API TechGear](https://techgear-yxm3.onrender.com/) |
| Documentación | FastAPI | [Swagger](https://techgear-yxm3.onrender.com/docs) |

### Variables de entorno en producción

**FastAPI — Render**

| Variable | Función |
|:--|:--|
| `MONGO_URI` | Conexión con MongoDB Atlas. |
| `SECRET_KEY` | Firma de tokens JWT. |
| `ADMIN_EMAILS` | Correos con permisos administrativos. |
| `PUBLIC_API_URL` | Dirección pública de la API. |
| `CORS_ORIGINS` | Orígenes autorizados. |

**Django — servicio web**

| Variable | Función |
|:--|:--|
| `API_URL` | Dirección pública de FastAPI. |
| `DJANGO_SECRET_KEY` | Clave de seguridad de Django. |
| `DJANGO_DEBUG` | Activación o desactivación del modo depuración. |
| `DJANGO_ALLOWED_HOSTS` | Dominios autorizados. |
| `DJANGO_SECURE_COOKIES` | Protección de cookies mediante HTTPS. |

Las variables deben configurarse desde el panel del servicio correspondiente y no directamente en el repositorio.

## 10. Seguridad

TechGear incorpora prácticas para proteger la información y controlar el acceso al sistema:

- Autenticación mediante tokens JWT.
- Contraseñas almacenadas mediante hash.
- Validación de información recibida.
- Control de permisos para operaciones administrativas.
- Variables sensibles fuera del código fuente.
- Protección de archivos privados mediante `.gitignore`.

### Buenas prácticas

- No compartir credenciales de MongoDB Atlas.
- No publicar archivos `.env`.
- Mantener las claves secretas fuera de GitHub.
- Utilizar contraseñas seguras.
- Actualizar las credenciales si llegan a exponerse.

## 11. Control de versiones

El proyecto utiliza Git y GitHub para administrar los cambios del código.

Comandos principales:

```bash
# Consultar cambios
git status

# Agregar archivos
git add .

# Crear un commit
git commit -m "Descripción de los cambios"

# Subir cambios
git push origin main

# Actualizar el repositorio local
git pull origin main
```

## 12. Autoría

<div align="center">

### TECHGEAR

**Proyecto de desarrollo de software**

Desarrollado como proyecto de aplicación de tecnologías web, integración de servicios y gestión de información.

---

<sub>Construido con Python, Django, FastAPI y MongoDB Atlas.</sub>

[Aplicación web](https://tech-gear-kappa.vercel.app/) · [Repositorio GitHub](https://github.com/joseismael25/TechGear)

</div>
