# Agenda de Contactos

Aplicación web CRUD de contactos construida con **Python + Flask + SQLite**.
Funciona en Windows y Debian/Linux sin configuración adicional.

## Requisitos

- Python 3.8 o superior
- pip

---

## Instalación y ejecución

### En Debian / Ubuntu (instancia AWS)

```bash
# 1. Clonar el repositorio
git clone https://github.com/TU_USUARIO/contacts-app.git
cd contacts-app

# 2. Instalar dependencias
pip3 install -r requirements.txt

# 3. Ejecutar la app
python3 app.py
```

La app estará disponible en: `http://<IP-de-tu-instancia>:5000`

> **Nota:** Si usas AWS, abre el puerto 5000 en el Security Group de la instancia (Inbound rule: TCP 5000).

---

### En Windows (instancia AWS vía RDP)

Abre **PowerShell** o **CMD**:

```powershell
# 1. Clonar el repositorio
git clone https://github.com/TU_USUARIO/contacts-app.git
cd contacts-app

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Ejecutar la app
python app.py
```

La app estará disponible en: `http://localhost:5000`  
O desde otra máquina: `http://<IP-de-tu-instancia>:5000`

---

## Base de datos

La BD se crea automáticamente como `contacts.db` (SQLite) en la misma carpeta al iniciar la app. No requiere instalación ni configuración de servidor de base de datos.

---

## Funcionalidades

| Operación | Descripción |
|-----------|-------------|
| **Listar** | Ver todos los contactos ordenados por nombre |
| **Buscar** | Filtrar por nombre o teléfono |
| **Crear**  | Agregar nuevo contacto (nombre y teléfono obligatorios) |
| **Editar** | Modificar datos de un contacto existente |
| **Eliminar** | Borrar un contacto con confirmación |

---

## Estructura del proyecto

```
contacts-app/
├── app.py              # Lógica principal (rutas CRUD)
├── requirements.txt    # Dependencias Python
├── contacts.db         # BD SQLite (se crea al ejecutar)
└── templates/
    ├── base.html       # Layout base
    ├── index.html      # Lista de contactos
    └── form.html       # Formulario crear/editar
```
