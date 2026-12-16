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

#CRIANDO A ROTA DE LISTAR CURSO
@app.route("/")
def home():
   
    cursos = curso_dao.listar_todos()
    return render_template("index.html", cursos=cursos)

#CRIANDO A ROTA DE CADASTRAR CURSO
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

#CRIANDO A ROTA DO UPDATE
@app.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    if request.method == "POST":
        nome_curso = request.form["nome_curso"]
        categoria = request.form["categoria"]
        carga_horaria = int(request.form["carga_horaria"])

        curso_atualizado = Cursos(nome_curso, categoria, carga_horaria, id=id)
        curso_dao.atualizar_curso(curso_atualizado)

        return redirect("/")

    cursos = curso_dao.listar_todos()
    curso = None
    for c in cursos:
        if c.id == id:
            curso = c
            break

    return render_template("editar.html", curso=curso)
    
#CRIANDO A ROTA EXCLUI/DELETE
@app.route("/excluir/<int:id>")
def excluir(id):
    curso_dao.excluir_curso(id)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)