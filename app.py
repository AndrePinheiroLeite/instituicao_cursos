from flask import Flask, render_template, request, redirect
from flask import Flask, render_template
from cursos import Cursos
from database import ConexaoBanco
from curso_dao import CursoDAO 

app = Flask(__name__)

db = ConexaoBanco()
db.conectar()
db.criar_tabelas()
curso_dao = CursoDAO(db)

@app.route("/")
def home():
   
    cursos = curso_dao.listar_todos()
    return render_template("index.html", cursos=cursos)

#Adicionando segunda rota
@app.route("/cadastrar", methods=["GET", "POST"])
def cadastrar():
    if request.method == "POST":
        nome_curso = request.form["nome_curso"]
        categoria = request.form["categoria"]
        carga_horaria = int(request.form["carga_horaria"])

        curso = Cursos(nome_curso, categoria, carga_horaria)
        curso_dao.salvar_curso(curso)

        return redirect("/")

    return render_template("cadastrar.html")

if __name__ == "__main__":
    app.run(debug=True)