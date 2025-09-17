from flask import Flask, jsonify, request

app = Flask(__name__)

# Lista inicial de productos
productos = [
    {"id": 1, "nombre": "Laptop", "precio": 5500},
    {"id": 2, "nombre": "Mouse", "precio": 150},
    {"id": 3, "nombre": "Teclado", "precio": 250}
]

# EJERCICIO 1
@app.route('/')
def inicio():
    return 'Bienvenido al sistema de productos'

@app.route('/acerca')
def acerca():
    return jsonify({
        "aplicacion": "Gestion de Productos",
        "version": 1.0,
        "autor": "Marisol"  
    })

# EJERCICIO 2 - API de Productos
@app.route('/productos', methods=['GET'])
def obtener_productos():
    return jsonify(productos)

@app.route('/productos/<int:id>', methods=['GET'])
def obtener_producto(id):
    producto = next((p for p in productos if p['id'] == id), None)
    if producto:
        return jsonify(producto)
    return jsonify({"error": "Producto no encontrado"}), 404

@app.route('/productos', methods=['POST'])
def agregar_producto():
    try:
        datos = request.get_json()
        
        if not datos or 'nombre' not in datos or 'precio' not in datos:
            return jsonify({"error": "Datos incompletos. Se requiere nombre y precio"}), 400
        
        nuevo_id = max(p['id'] for p in productos) + 1 if productos else 1
        
        nuevo_producto = {
            "id": nuevo_id,
            "nombre": datos['nombre'],
            "precio": datos['precio']
        }
        
        productos.append(nuevo_producto)
        return jsonify({"mensaje": "Producto agregado correctamente"}), 201
        
    except Exception as e:
        return jsonify({"error": "Error al procesar la solicitud"}), 500

@app.route('/productos/<int:id>', methods=['DELETE'])
def eliminar_producto(id):
    global productos
    producto_index = next((i for i, p in enumerate(productos) if p['id'] == id), None)
    
    if producto_index is not None:
        productos.pop(producto_index)
        return jsonify({"mensaje": "Producto eliminado correctamente"})
    
    return jsonify({"error": "Producto no encontrado"}), 404

if __name__ == '__main__':
    app.run(debug=True)