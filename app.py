from flask import Flask, jsonify, request, send_from_directory
import jwt
from datetime import datetime, timedelta
import json
import os
import uuid
from datetime import datetime

from werkzeug.security import generate_password_hash
from werkzeug.security import check_password_hash

SECRET_KEY = "tu_clave_secreta"

# Tiempo de expiración del token (por ejemplo, 1 hora)
TOKEN_EXPIRATION_HOURS = 5


app = Flask(__name__)

# Ruta al archivo JSON
DATA_FILE = 'Users.json'
MISSING_FILE ='Missing.json'
MASCOTAS_FILE = 'Mascotas.json'
IMG_FOLDER = "img"

#===================================================================================================================================

# Utilidad para convertir a datetime y a string ISO
def parse_date(value):
    if isinstance(value, str):
        try:
            return datetime.fromisoformat(value)
        except ValueError:
            pass
    return value

def iso_format(value):
    if isinstance(value, datetime):
        return value.isoformat()
    return value

#===================================================================================================================================
# Función para cargar datos desde el archivo JSON
def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, 'r', encoding='utf-8') as file:
        return json.load(file)

def load_missing():
    if not os.path.exists(MISSING_FILE):
        return []
    with open(MISSING_FILE, 'r', encoding='utf-8') as file:
        return json.load(file)

def load_mascotas():
    if not os.path.exists(MASCOTAS_FILE):
        return []
    with open(MASCOTAS_FILE, 'r', encoding='utf-8') as file:
        return json.load(file)

#===================================================================================================================================
# Función para guardar datos en el archivo JSON
def save_missing(data):
    with open(MISSING_FILE, 'w', encoding='utf-8') as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

def save_data(data):
    with open(DATA_FILE, 'w', encoding='utf-8') as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

def save_mascotas(data):
    with open(MASCOTAS_FILE, 'w', encoding='utf-8') as file:
        json.dump(data, file, ensure_ascii=False, indent=4)



#===================================================================================================================================
# Ruta para crear una mascota
@app.route('/pets', methods=['POST'])
def create_pet():
    data = request.get_json()
    id = data.get('id')
    name = data.get('name')
    user_id = data.get('userId')
    age = data.get('age')
    type = data.get('type')
    description = data.get('description')
    image = data.get('image')
    race = data.get('race')
    gender = data.get('gender')
    home = data.get('home')

    pet = {
        'id': id,
        'name': name,
        'userId': user_id,
        'age': age,
        'type': type,
        'description': description,
        'image': image,
        'race': race,
        'gender': gender,
        'home': home

    }

    pets = load_mascotas()
    pets.append(pet)
    save_mascotas(pets)
    return jsonify(pet), 201
    



#===================================================================================================================================
# Ruta para mostrar todas las mascotas
@app.route('/pets', methods=['GET'])
def get_all_pets():
    pets = load_mascotas()
    return jsonify(pets), 200

#===================================================================================================================================
# Ruta para buscar una mascota por ID
@app.route('/pets/<string:id>', methods=['GET'])
def get_pet_by_id(id):
    pets = load_mascotas()
    pet = next((p for p in pets if p['id'] == id), None)
    if pet:
        return jsonify(pet), 200
    return jsonify({"error": "Mascota no encontrada"}), 404


#===================================================================================================================================
# Ruta para actualizar una mascota existente
@app.route('/pets/<string:id>', methods=['PUT'])
def update_pet(id):
    pets = load_mascotas()
    pet = next((p for p in pets if p['id'] == id), None)
    if not pet:
        return jsonify({"error": "Mascota no encontrada"}), 404

    # Obtener los datos actualizados del cuerpo de la solicitud
    updated_data = request.get_json()
    pet.update(updated_data)
    save_mascotas(pets)
    return jsonify(pet), 200

#===================================================================================================================================
# Ruta para eliminar una mascota
@app.route('/pets/<string:id>', methods=['DELETE'])
def delete_pet(id):
    pets = load_mascotas()
    pet = next((p for p in pets if p['id'] == id), None)
    if not pet:
        return jsonify({"error": "Mascota no encontrada"}), 404

    pets.remove(pet)
    save_mascotas(pets)
    return jsonify({"message": "Mascota eliminada correctamente"}), 200
    

#===================================================================================================================================
# Ruta para mostrar todos los usuarios
@app.route('/users', methods=['GET'])
def get_all_users():
    users = load_data()
    return jsonify(users), 200

#===================================================================================================================================
# Ruta para buscar un usuario por ID
@app.route('/users/<string:id>', methods=['GET'])
def get_persona_by_id(id):
    users = load_data()
    persona = next((p for p in users if p['id'] == id), None)
    if persona:
        return jsonify(persona), 200
    return jsonify({"error": "Persona no encontrada"}), 404

#===================================================================================================================================
# Ruta para actualizar un usuario existente
@app.route('/users/<string:id>', methods=['PUT'])
def update_persona(id):
    users = load_data()
    persona = next((p for p in users if p['id'] == id), None)
    if not persona:
        return jsonify({"error": "Persona no encontrada"}), 404

    # Obtener los datos actualizados del cuerpo de la solicitud
    updated_data = request.get_json()
    persona.update(updated_data)
    save_data(users)
    return jsonify(persona), 200

#===================================================================================================================================
# Ruta para eliminar un usuario
@app.route('/users/<string:id>', methods=['DELETE'])
def delete_persona(id):
    users = load_data()
    persona = next((p for p in users if p['id'] == id), None)
    if not persona:
        return jsonify({"error": "Persona no encontrada"}), 404

    users.remove(persona)
    save_data(users)
    return jsonify({"message": "Persona eliminada correctamente"}), 200

#===================================================================================================================================
# Ruta para obtener todas las mascotas perdidas
@app.route('/missing', methods=['GET'])
def get_all_missing_pets():
    missing_pets = load_missing()
    return jsonify(missing_pets), 200

#===================================================================================================================================
# Ruta para obtener una mascota perdida por su ID
@app.route('/missing/<missing_id>', methods=['GET'])
def get_missing_pet_by_id(missing_id):
    missing_pets = load_missing()
    missing_pet = next((pet for pet in missing_pets if pet['id'] == missing_id), None)

    if missing_pet:
        return jsonify(missing_pet), 200
    else:
        return jsonify({'message': 'Registro de mascota perdida no encontrado'}), 404

#===================================================================================================================================
# Ruta para crear un nuevo registro de mascota perdida (recibiendo objetos User y Pet completos)

@app.route('/missing', methods=['POST'])
def create_missing_pet():
    try:
        data = request.get_json()
        pet_data = data.get('pet')
        id = data.get('id')
        user_name = data.get('userName')
        user_id = data.get('userId')
        user_image = data.get('userImage')
        latitude = data.get('latitude')
        longitude = data.get('longitude')
        description = data.get('description')
        date_str = data.get('date')
        time_str = data.get('time')
        contact_number = data.get('contactNumber')
        is_whatsapp = data.get('isWhatsapp')
        location_image = data.get('locationImage')
        barrio = data.get('barrio')

        if not pet_data or not all([latitude, longitude, description]):
            return jsonify({'message': 'Faltan datos obligatorios (pet, user, latitude, longitude, description)'}), 400

        # Parsea las fechas correctamente o lanza error controlado
        try:
            date_obj = parse_date(date_str) if date_str else datetime.now()
            time_obj = parse_date(time_str) if time_str else datetime.now()
        except Exception as e:
            return jsonify({'message': f'Error al parsear fecha/hora: {str(e)}'}), 400

        new_missing = {
            'id': id,
            'pet': pet_data,
            'userName': user_name,
            'userId': user_id,
            'userImage': user_image,
            'latitude': latitude,
            'longitude': longitude,
            'date': iso_format(date_obj),
            'time': iso_format(time_obj),
            'description': description,
            'contactNumber': contact_number,
            'isWhatsapp': is_whatsapp,
            'locationImage': location_image,
            'barrio': barrio
        }

        missing_pets = load_missing()
        missing_pets.append(new_missing)
        save_missing(missing_pets)

        return jsonify(new_missing), 201

    except Exception as e:
        print("🔥 Error en el servidor:", e)
        return jsonify({'message': f'Error interno del servidor: {str(e)}'}), 500
#===================================================================================================================================
# Ruta para actualizar un registro de mascota perdida

@app.route('/missing/<missing_id>', methods=['PUT'])
def update_missing_pet(missing_id):
    missing_pets = load_missing()
    missing_pet_index = next((index for (index, d) in enumerate(missing_pets) if d['id'] == missing_id), None)

    if missing_pet_index is None:
        return jsonify({'message': 'Registro de mascota perdida no encontrado'}), 404

    data = request.get_json()

    # Validar y convertir si se incluyen date/time
    if 'date' in data:
        data['date'] = iso_format(parse_date(data['date']))
    if 'time' in data:
        data['time'] = iso_format(parse_date(data['time']))

    missing_pets[missing_pet_index].update(data)
    save_missing(missing_pets)

    return jsonify(missing_pets[missing_pet_index]), 200

#===================================================================================================================================
# Ruta para eliminar un registro de mascota perdida
@app.route('/missing/<missing_id>', methods=['DELETE'])
def delete_missing_pet(missing_id):
    missing_pets = load_missing()
    initial_length = len(missing_pets)
    missing_pets = [pet for pet in missing_pets if pet['id'] != missing_id]

    if len(missing_pets) < initial_length:
        save_missing(missing_pets)
        return jsonify({'message': 'Registro de mascota perdida eliminado'}), 200
    else:
        return jsonify({'message': 'Registro de mascota perdida no encontrado'}), 404

#===================================================================================================================================
# Ruta para registrar un nuevo usuario
@app.route('/register', methods=['POST'])
def register_user():
    # Obtener los datos enviados en la solicitud
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')
    password = data.get('password')
  

    
    # Validar que se proporcionen todos los campos requeridos
    if not name or not email or not password:
        return jsonify({"error": "Todos los campos son obligatorios"}), 400

    # Cargar los usuarios existentes
    usuarios = load_data()

    if any(usuario.get('email') == email for usuario in usuarios):
        return jsonify({"error": "El email ya está registrado", "success": False}), 409
    # Validar que el email no esté registrado previamente
   
    # Generar un ID único para el nuevo usuario
    user_id = str(uuid.uuid4())
    hashed_password = generate_password_hash(password)

    # Crear el nuevo usuario
    nuevo_usuario = {
        "id": user_id,
        "name": name,
        "email": email,
        "imageUser": "",
        "password": hashed_password,
        "contactNumber": "",
        "isWhatsapp": False,
        "pushNotificationToken": [],
        "latitude": 0,
        "longitude": 0
    }

    # Agregar el nuevo usuario a la lista
    usuarios.append(nuevo_usuario)

    # Guardar los datos actualizados en el archivo JSON
    save_data(usuarios)

    # Devolver una respuesta exitosa
    return jsonify({"message": "Usuario registrado correctamente", "user": nuevo_usuario, "success": True}), 201

#===================================================================================================================================
@app.route('/login', methods=['POST'])
def login():
    # Obtener los datos enviados en la solicitud
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    # Validar que se proporcionen todos los campos requeridos
    if not email or not password:
        return jsonify({"error": "email y password son obligatorios"}), 400

    # Cargar los usuarios existentes
    usuarios = load_data()

    # Buscar un usuario con el email proporcionado
    usuario = next((u for u in usuarios if u.get('email') == email), None)

    # Si no se encuentra el usuario, devolver un error
    if not usuario:
        return jsonify({"error": "email no registrado"}), 404

    # Verificar si la password coincide
    if not check_password_hash(usuario.get('password'), password):
        return jsonify({"error": "password incorrecta"}), 401


    # Generar el token JWT
    payload = {
        "id": usuario.get('id'),
        "email": usuario.get('email'),
        "name": usuario.get('name'),
        "exp": datetime.utcnow() + timedelta(hours=TOKEN_EXPIRATION_HOURS)  # Expiración del token
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")

    # Devolver una respuesta exitosa con el token
    return jsonify({
        "message": "Inicio de sesión exitoso",
        "user": {
            "id": usuario.get('id'),
            "name": usuario.get('name'),
            "imageUser": usuario.get('imageUser'),
            "email": usuario.get('email'),
            "contactNumber":  usuario.get('contactNumber'),
            "pets":  usuario.get('pets'),
            "isWhatsapp":  usuario.get('isWhatsapp'),
            "latitude":  usuario.get('latitude'),
            "longitude":  usuario.get('longitude'),
            "pushNotificationToken":  usuario.get('pushNotificationToken'),
            "imageUser": usuario.get('imageUser'),

            
        },
        "token": token , # Incluir el token en la respuesta,
        "success": True
    }), 200


#===================================================================================================================================
# Guardar la imagen en la carpeta 'img' y retornar la URL de la imagen en la aplicación
def save_image(image_data, image_name):
    """Guarda una imagen en la carpeta 'img' con un name único."""
    
    # Crear la carpeta 'img' si no existe
    img_folder = "img"
    os.makedirs(img_folder, exist_ok=True)
    
    # Obtener la extensión original del archivo
    extension = ".png"  # Valor por defecto
    if image_data and "." in image_data.filename:
        extension = os.path.splitext(image_data.filename)[1]  # Extrae la extensión
    
    # Generar un name único
    unique_filename = f"{image_name}_{uuid.uuid4().hex}{extension}"
    
    # Ruta completa para guardar la imagen
    image_path = os.path.join(img_folder, unique_filename)
    
    try:
        # Guardar la imagen en modo binario
        image_data.save(image_path)
        return unique_filename  # Retornar el name generado
    except Exception as e:
        print(f"Error guardando la imagen: {e}")
        return None  # Retornar None en caso de error


#===================================================================================================================================
# Ruta para guardar una imagen
@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({"error": "No file provided"}), 400
    
    file = request.files['file']
    filename = save_image(file, "img_user")
    
    if filename:
        return jsonify({"message": "Imagen guardada", "filename": filename}), 200
    else:
        return jsonify({"error": "Error al guardar la imagen"}), 500


#===================================================================================================================================
# Ruta para servir imágenes desde la carpeta img
@app.route('/file/<filename>')
def get_image(filename):
    """Servir imágenes desde la carpeta img"""
    return send_from_directory("img", filename)

#===================================================================================================================================
# Ruta para eliminar una imagen
@app.route("/deleteImage", methods=["DELETE"])
def delete_image():
    try:
        data = request.get_json()
        image_url = data.get("image_url")

        if not image_url:
            return jsonify({"error": "No se proporcionó la URL de la imagen"}), 400

        # Extraer el name de la imagen desde la URL
        filename = os.path.basename(image_url)

        # Ruta completa de la imagen en el servidor
        image_path = os.path.join(IMG_FOLDER, filename)

        # Verificar si la imagen existe y eliminarla
        if os.path.exists(image_path):
            os.remove(image_path)
            return jsonify({"message": f"Imagen {filename} eliminada"}), 200
        else:
            return jsonify({"error": "Imagen no encontrada"}), 404

    except Exception as e:
        return jsonify({"error": str(e)}), 500


#===================================================================================================================================
# Ejecutar la aplicación
if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)