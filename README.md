
---

### ⚙️ **README - Backend (`/backend/README.md`)**

```markdown
# 🐾 FindMyPet - Backend

Backend desarrollado en **Python** para la gestión de usuarios, mascotas y publicaciones del sistema **FindMyPet**.

---

## 🧠 Descripción general

Este backend proporciona:
- Autenticación de usuarios
- CRUD de mascotas
- Publicaciones de mascotas perdidas
- Envío de notificaciones basadas en ubicación
- Soporte para chips de identificación
- Búsqueda de mascotas y filtrado por zonas

---

## 🔧 Tecnologías utilizadas

- Python 3.10+
- Flask (o FastAPI, si se actualiza)
- SQLite / PostgreSQL
- JWT (para autenticación)
- Geopy (para geolocalización)
- REST API (estructura modular)
- CORS

---

## 🛠 Endpoints principales

| Método | Endpoint                  | Descripción                         |
|--------|---------------------------|-------------------------------------|
| POST   | `/auth/register`          | Registrar nuevo usuario             |
| POST   | `/auth/login`             | Autenticación con JWT               |
| GET    | `/mascotas/`              | Obtener todas las mascotas propias |
| POST   | `/mascotas/`              | Crear nueva mascota                 |
| PUT    | `/mascotas/:id`           | Editar mascota                      |
| DELETE | `/mascotas/:id`           | Eliminar mascota                    |
| POST   | `/publicaciones/`         | Crear publicación perdida           |
| GET    | `/publicaciones/zonales`  | Filtrar publicaciones por zona     |

---

## 🔐 Seguridad

- Contraseñas cifradas con **bcrypt**
- Autenticación con **JWT**
- Validación de entrada (campos obligatorios, longitud, etc.)

---

## 🗄 Estructura del proyecto

