from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

users_db = []
current_id = 1

def get_next_id():
    global current_id
    id_to_return = current_id
    current_id += 1
    return id_to_return

# Usuário inicial de teste
users_db.append({
    "id": get_next_id(),
    "name": "Usuario Exemplo",
    "email": "exemplo@email.com"
})

@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "API Connect rodando com sucesso!"}), 200

# 1. LISTAGEM GERAL (GET)
@app.route("/users", methods=["GET"])
def get_users():
    return jsonify({"data": users_db}), 200

# 2. CADASTRO COM VALIDAÇÃO (POST)
@app.route("/users", methods=["POST"])
def create_user():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Requisição inválida. Envie um JSON válido."}), 400

    name = data.get("name")
    email = data.get("email")

    if not name or not isinstance(name, str) or not name.strip():
        return jsonify({"error": "O campo 'name' é obrigatório."}), 400

    if not email or not isinstance(email, str) or not email.strip():
        return jsonify({"error": "O campo 'email' é obrigatório."}), 400

    new_user = {
        "id": get_next_id(),
        "name": name.strip(),
        "email": email.strip()
    }
    users_db.append(new_user)

    return jsonify({"data": new_user}), 201

# 3. BUSCA POR ID (GET)
@app.route("/users/<int:user_id>", methods=["GET"])
def get_user_by_id(user_id):
    user = next((u for u in users_db if u["id"] == user_id), None)
    if user is None:
        return jsonify({"error": "Usuário não encontrado."}), 404
    return jsonify({"data": user}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)