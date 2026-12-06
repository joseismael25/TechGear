<div align="center">

# TechGear

### Tecnología, catálogo y gestión en un solo lugar.

Aplicación web para consultar productos tecnológicos y gestionar usuarios, inventario e información de pedidos.

<p>
  <a href="https://tech-gear-kappa.vercel.app/"><strong>Ver sitio web</strong></a>
  &nbsp; · &nbsp;
  <a href="https://techgear-yxm3.onrender.com/docs"><strong>Documentación de la API</strong></a>
</p>

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django" />
  <img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI" />
  <img src="https://img.shields.io/badge/MongoDB_Atlas-47A248?style=for-the-badge&logo=mongodb&logoColor=white" alt="MongoDB Atlas" />
  <img src="https://img.shields.io/badge/Render-000000?style=for-the-badge&logo=render&logoColor=white" alt="Render" />
</p>

</div>

---

## Sobre el proyecto

**TechGear** es una plataforma web orientada a la gestión de una tienda de productos tecnológicos. El proyecto separa la interfaz y la lógica de negocio para mantener una estructura organizada y facilitar su mantenimiento.

- **Django** presenta las páginas y gestiona la experiencia de navegación.
- **FastAPI** expone los servicios REST, valida las solicitudes y administra las operaciones de la aplicación.
- **MongoDB Atlas** almacena la información persistente del sistema.

## Funcionalidades principales

| Módulo | Funcionalidades |
|:--|:--|
| **Usuarios** | Registro, inicio y cierre de sesión, consulta del perfil y roles de acceso. |
| **Productos** | Consulta del catálogo y operaciones de creación, edición y eliminación para administradores. |
| **Imágenes** | Carga y consulta de imágenes asociadas a productos. |
| **Pedidos** | Creación y consulta de pedidos asociados al usuario autenticado. |
| **Administración** | Acceso a funciones de gestión según el rol del usuario. |

## Arquitectura

La aplicación utiliza una arquitectura dividida en dos servicios: la web y la API. La API es la encargada de comunicarse con MongoDB Atlas.

```mermaid
flowchart TD
    A[Usuario / Navegador] --> B[Aplicación web · Django]
    B -->|Solicitudes HTTP y JWT| C[API REST · FastAPI]
    C --> D[(MongoDB Atlas)]
```

### Base de datos

TechGear utiliza **MongoDB Atlas como única base de datos persistente**. La base de datos de la aplicación se llama `techgear_db` y se conecta mediante la variable de entorno `MONGO_URI`.

| Colección | Contenido |
|:--|:--|
| `users` | Datos de usuarios, correo, contraseña protegida mediante hash y rol. |
| `products` | Información de los productos del catálogo. |
| `product_images` | Imágenes gestionadas por la API. |
| `orders` | Pedidos y sus productos asociados. |

Django no utiliza SQLite para almacenar los datos de negocio. La autenticación de usuarios se gestiona desde FastAPI con JWT; Django mantiene la sesión web mediante cookies firmadas.

## Tecnologías

| Tecnología | Responsabilidad |
|:--|:--|
| Python | Lenguaje principal. |
| Django | Aplicación web, vistas y plantillas. |
| FastAPI | API REST y lógica de negocio. |
| MongoDB Atlas | Almacenamiento de datos. |
| PyMongo Async | Conexión asíncrona y operaciones con MongoDB. |
| Pydantic | Validación de datos. |
| JWT | Autenticación mediante tokens. |
| HTML, CSS y JavaScript | Interfaz y comportamiento del sitio. |
| Pillow | Procesamiento de imágenes. |
| Render / Vercel | Servicios de despliegue utilizados en el proyecto. |
| Git y GitHub | Control de versiones y colaboración. |

## Estructura del repositorio

```text
TechGear/
├── techgear_api/
│   ├── db/
│   │   └── database.py          # Conexión con MongoDB Atlas
│   ├── models/
│   │   └── schemas.py           # Esquemas y validaciones
│   ├── main.py                  # Endpoints y lógica de la API
│   ├── requirements.txt
│   └── .env.example
├── techgear_web/
│   ├── store/
│   │   ├── templates/           # Plantillas HTML
│   │   ├── static/              # Archivos estáticos
│   │   └── views.py             # Vistas de la aplicación
│   ├── techgear_web/
│   │   └── settings.py          # Configuración de Django
│   ├── requirements.txt
│   └── .env.example
├── manage.py
├── .gitignore
└── README.md
```

## Requisitos

Antes de ejecutar el proyecto, asegúrate de tener:

- Python 3.13.5 para ejecutar localmente y en el servicio de Render.
- Git instalado.
- Una cuenta y un clúster disponible en [MongoDB Atlas](https://www.mongodb.com/atlas).
- Un editor de código, por ejemplo [Visual Studio Code](https://code.visualstudio.com/).

## Instalación y configuración local

### 1. Clonar el repositorio

```bash
git clone https://github.com/joseismael25/TechGear.git
cd TechGear
```

### 2. Configurar la API

Desde la carpeta raíz, abre una terminal y ejecuta:

```powershell
cd techgear_api
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Abre `techgear_api/.env` y configura las variables:

| Variable | Descripción |
|:--|:--|
| `MONGO_URI` | URI de conexión a MongoDB Atlas, utilizando la base `techgear_db`. |
| `SECRET_KEY` | Clave privada utilizada para firmar los tokens JWT. |
| `ADMIN_EMAILS` | Correos que deben tener rol administrador, separados por coma. |
| `PUBLIC_API_URL` | URL pública de la API; en local utiliza `http://127.0.0.1:8000`. |
| `CORS_ORIGINS` | Orígenes permitidos cuando el navegador consume la API directamente. |

Ejemplo de formato para `MONGO_URI` (reemplaza los valores; no copies credenciales reales en el repositorio):

```env
MONGO_URI=mongodb+srv://USUARIO:CONTRASENA@CLUSTER.mongodb.net/techgear_db?retryWrites=true&w=majority
```

### 3. Configurar la aplicación web

Abre una **segunda terminal** desde la carpeta raíz del proyecto:

```powershell
cd techgear_web
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Edita `techgear_web/.env`:

| Variable | Descripción |
|:--|:--|
| `API_URL` | URL donde se está ejecutando FastAPI. En local: `http://127.0.0.1:8000`. |
| `DJANGO_SECRET_KEY` | Clave privada de Django; debe ser diferente de la clave JWT. |
| `DJANGO_DEBUG` | `True` para desarrollo local. |
| `DJANGO_ALLOWED_HOSTS` | Hosts permitidos, por ejemplo `127.0.0.1,localhost`. |
| `DJANGO_SECURE_COOKIES` | `False` en local HTTP; `True` cuando se utiliza HTTPS en producción. |

> **Importante:** los archivos `.env` contienen configuración privada. No los subas a GitHub. Los archivos `.env.example` sirven como plantilla y no deben contener contraseñas ni claves reales.

## Ejecutar el proyecto

Se necesitan **dos terminales**, una para la API y otra para la aplicación web.

<details>
<summary><strong>Terminal 1 · Iniciar FastAPI</strong></summary>

Desde la carpeta `techgear_api`:

```powershell
.venv\Scripts\Activate.ps1
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Direcciones locales:

- API: http://127.0.0.1:8000/
- Estado de conexión: http://127.0.0.1:8000/health
- Swagger: http://127.0.0.1:8000/docs

</details>

<details>
<summary><strong>Terminal 2 · Iniciar Django</strong></summary>

Desde la carpeta `techgear_web`:

```powershell
.venv\Scripts\Activate.ps1
python manage.py runserver 8001
```

Aplicación web: http://127.0.0.1:8001/

</details>

> Django está configurado sin una base de datos persistente propia. Los datos de usuarios, productos, imágenes y pedidos se gestionan en MongoDB Atlas a través de FastAPI. No ejecutes migraciones para crear una base SQLite.

## API REST

La documentación interactiva de FastAPI permite consultar los parámetros, respuestas y esquemas de cada endpoint desde `/docs`.

| Método | Ruta | Descripción | Acceso |
|:--:|:--|:--|:--|
| `GET` | `/` | Información básica de la API. | Público |
| `GET` | `/health` | Verifica la disponibilidad de la API y MongoDB. | Público |
| `POST` | `/users` | Registra un usuario. | Público |
| `POST` | `/auth/login` | Inicia sesión y devuelve un JWT. | Público |
| `GET` | `/users/me` | Consulta el perfil autenticado. | JWT |
| `GET` | `/users` | Lista los usuarios. | Administrador |
| `GET` | `/products` | Consulta los productos. | Público |
| `GET` | `/products/{id}` | Consulta un producto. | Público |
| `POST` | `/products` | Crea un producto. | Administrador |
| `PUT` | `/products/{id}` | Actualiza un producto. | Administrador |
| `DELETE` | `/products/{id}` | Elimina un producto. | Administrador |
| `POST` | `/images` | Carga una imagen. | Administrador |
| `GET` | `/images/{image_id}` | Consulta una imagen. | Público |
| `POST` | `/orders` | Crea un pedido. | JWT |
| `GET` | `/orders` | Consulta los pedidos del usuario autenticado. | JWT |

## Despliegue

La aplicación se despliega en dos servicios: FastAPI en Render y Django en Vercel. MongoDB Atlas solo recibe conexiones desde FastAPI; Django consulta la API mediante `API_URL`.

### 1. MongoDB Atlas

- Mantén la base de datos `techgear_db` dentro del clúster existente.
- Crea o utiliza un usuario de base de datos con permisos sobre `techgear_db`.
- En **Security → Network Access**, autoriza los rangos de salida del servicio de Render.
- Copia la URI desde **Connect → Drivers** y asegúrate de que incluya `/techgear_db`.
- Si la contraseña contiene caracteres especiales, codifícalos para URL antes de usar la URI.

### 2. API · FastAPI en Render

| Configuración | Valor |
|:--|:--|
| Root Directory | `techgear_api` |
| Build Command | `pip install -r requirements.txt` |
| Start Command | `uvicorn main:app --host 0.0.0.0 --port $PORT` |
| Health Check Path | `/health/ready` (también funciona `/health`) |
| Python | `3.13.5` (configúralo en Render con `PYTHON_VERSION=3.13.5`; no se necesita archivo adicional) |

Para usar un archivo `.env` en producción, en Render abre **Environment → Secret Files → Add Secret File**.
Pon como nombre `.env` y pega el contenido de `techgear_api/.env` (basado en `.env.example`). Render lo montará como `/etc/secrets/.env`, ruta que ya lee el código. No subas ese archivo a GitHub.

Como alternativa, puedes introducir las mismas claves desde **Environment Variables** de Render. No uses ambos métodos con valores distintos.

Variables necesarias dentro de ese `.env`:

| Variable | Valor |
|:--|:--|
| `MONGO_URI` | URI privada de Atlas para `techgear_db` |
| `SECRET_KEY` | Clave aleatoria larga para JWT |
| `ADMIN_EMAILS` | Correo del administrador; varios separados por coma |
| `PUBLIC_API_URL` | `https://techgear-yxm3.onrender.com` |
| `CORS_ORIGINS` | `https://tech-gear-kappa.vercel.app` |

La API usa PyMongo Async para comunicarse con Atlas. No desactives TLS ni agregues opciones `tlsInsecure` o `tlsAllowInvalidCertificates`. En Vercel, configura las variables de Django desde **Settings → Environment Variables**; no subas el `.env` de la API ni `MONGO_URI` a Vercel.

### 3. Aplicación web · Django en Vercel

En la configuración del proyecto Vercel:

- **Root Directory:** `techgear_web`.
- **Framework Preset:** Django (detección automática si aparece).
- Mantén el `requirements.txt` de esa carpeta y el `manage.py` que están dentro de `techgear_web`.
- No configures `MONGO_URI` en Vercel: solo la API de Render debe conectarse a Atlas.

Variables de entorno en Vercel (Production):

| Variable | Valor |
|:--|:--|
| `API_URL` | `https://techgear-yxm3.onrender.com` |
| `DJANGO_SECRET_KEY` | Otra clave aleatoria larga, distinta de `SECRET_KEY` |
| `DJANGO_DEBUG` | `False` |
| `DJANGO_ALLOWED_HOSTS` | `tech-gear-kappa.vercel.app,.vercel.app` |
| `CSRF_TRUSTED_ORIGINS` | `https://tech-gear-kappa.vercel.app,https://*.vercel.app` |
| `DJANGO_SECURE_COOKIES` | `True` |

Después de guardar las variables, despliega primero la API de Render y confirma que `/health/ready` (o `/health`) devuelva `{"status":"ok","database":"connected"}`. Luego haz un Redeploy de Vercel.

### 4. Comprobación final

1. Abre `https://techgear-yxm3.onrender.com/health` y confirma la conexión con Atlas.
2. Abre `https://tech-gear-kappa.vercel.app/` y comprueba que el catálogo cargue.
3. Prueba el registro y el inicio de sesión.
4. Comprueba que el correo indicado en `ADMIN_EMAILS` tenga rol administrador.

No publiques los valores reales de `MONGO_URI`, `SECRET_KEY` ni `DJANGO_SECRET_KEY` en GitHub o en capturas.

## Solución de problemas

| Problema | Qué revisar |
|:--|:--|
| La API no inicia | Logs del servicio, dependencias y comando de inicio. |
| `/health` indica que no hay conexión | `MONGO_URI`, usuario, contraseña, nombre de base de datos y reglas de Network Access en Atlas. |
| No funciona el registro | Disponibilidad de MongoDB, logs de FastAPI y respuesta del endpoint `POST /users`. |
| El inicio de sesión falla | Que el usuario exista en `techgear_db`, las credenciales y la respuesta de `POST /auth/login`. |
| La web no obtiene productos | Que `API_URL` apunte a la URL correcta de FastAPI y que la API esté disponible. |
| Error de host en Django | Revisa `DJANGO_ALLOWED_HOSTS` y agrega el dominio real de la aplicación web. |
| No aparecen los estilos | Revisa la ejecución de `collectstatic` y la configuración de archivos estáticos. |

## Control de versiones y seguridad

El archivo `.gitignore` excluye archivos que no deben formar parte del repositorio, como:

- Variables de entorno y archivos `.env` reales.
- Entornos virtuales y caché de Python.
- Bases de datos SQLite locales y archivos generados.
- Archivos temporales, reportes de cobertura y configuraciones locales del editor.

Si un archivo `.env` ya fue agregado al seguimiento de Git, agregarlo a `.gitignore` no lo quita automáticamente. Para dejar de rastrearlo (sin borrar el archivo local), ejecuta:

```bash
git rm --cached techgear_api/.env techgear_web/.env
git add .gitignore techgear_api/.env.example techgear_web/.env.example
git commit -m "chore: proteger variables de entorno"
```

**Buenas prácticas:**

- Nunca publiques `MONGO_URI`, contraseñas, `SECRET_KEY` ni `DJANGO_SECRET_KEY`.
- Mantén los archivos `.env.example` sin credenciales reales.
- Si una credencial se expone, cámbiala desde el proveedor correspondiente y actualiza la variable del servicio desplegado.
- No subas carpetas `.venv`, `__pycache__` ni archivos generados.

---

<div align="center">

**TechGear** · Proyecto de desarrollo de software

<sub>Documentación del proyecto · Mantén esta guía actualizada cuando cambien las rutas, variables o servicios desplegados.</sub>

</div>
