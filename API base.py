from flask import Flask, jsonify, resquest

app = Flask(__name__)

usuarios =[]

@app.route("/usuario", methods =["GET"])
def listar_usuarios():
    pass

@app.route("usuarios/<int:id>", methods=[GET])
def listar_usuarios(id):
    pass

@app.route("usuarios", methods=[POST])
def Criar_usuarios():
    pass

@app.route("usuarios/<int:id>", methods=[PUT])
def atualizar_usuarios(id):
    pass

@app.route("usuarios", methods=[DELETE])
def Deletar_usuarios(id):
    pass

app.run(debug=True)