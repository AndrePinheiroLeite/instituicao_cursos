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


if __name__ == "__main__":
    app.run(debug=True)