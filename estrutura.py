from flask import Flask, jsonify, request

app = Flask(__name__)


alunos = [
    {"id": 1, "nome": "Alex", "idade": 19},
    {"id": 2, "nome": "Andrey", "idade": 18}
]



@app.route("/")
def home():
    return "API de alunos funcionando!"

@app.route("/alunos", methods=["GET"])
def listar_alunos():
    return jsonify(alunos)

@app.route("/alunos", methods=["POST"])
def adicionar_carro():
    novo_alunos = request.get_json()
    alunos.append(novo_alunos)
    return jsonify({"mensagem": "Aluno adicionado com sucesso!", "aluno": novo_alunos})
{
  "id": 4,
  "nome": "Amilton",
  "idade": "17"
}

@app.route("/alunos/<int:id>", methods=["PUT"])
def atualizar_alunos(id):
    for alunos in alunos:
        if alunos["id"] == id:
            dados = request.get_json()
            alunos.update(dados)
            return jsonify({"mensagem": "Aluno atualizado!", "Aluno": alunos})
    return jsonify({"erro": "Aluno não encontrado!"}), 404

@app.route("/alunos/<int:id>", methods=["DELETE"])
def deletar_alunos(id):
    for alunos in alunos:
        if alunos["id"] == id:
            alunos.remove(alunos)
            return jsonify({"mensagem": "Aluno removido!"})
    return jsonify({"erro": "Aluno não encontrado!"}), 404
if __name__ == "__main__":
    app.run(debug=True)