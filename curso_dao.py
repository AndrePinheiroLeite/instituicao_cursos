import sqlite3
from cursos import Cursos

class CursoDAO:
    def __init__(self, db):
        self.db = db

    def salvar_curso(self,curso):
        try:
            sql = """
                 INSERT INTO cursos(nome_curso, categoria, carga_horaria)
                 VALUES (?,?,?)
            """
            valores = (curso.nome_curso, curso.categoria, curso.carga_horaria)
            self.db.cursor.execute(sql,valores)
            self.db.conexao.commit()
            print("CURSO SALVO COM SUCESSO!: ")
        except sqlite3.Error as e:
            print(f"ERRO AO SALVAR CURSO: {e}")

    def listar_todos(self):
        self.db.cursor.execute("SELECT * FROM cursos")
        linhas = self.db.cursor.fetchall()

        cursos = []
        for linha in linhas:
            curso = Cursos(
                id=linha[0],
                nome_curso=linha[1],
                categoria=linha[2],
                carga_horaria=linha[3],
            )
            cursos.append(curso)


        return cursos

    def atualizar_curso(self, curso):
        try:
            sql = """
                UPDATE cursos
                SET nome_curso = ?, categoria = ?, carga_horaria = ?
                WHERE id = ?  
            """
            valores = (curso.nome_curso, curso.categoria, curso.carga_horaria, curso.id)
            self.db.cursor.execute(sql, valores)
            self.db.conexao.commit()
            print("CURSO ATUALIZADO COM SUCESSO NO BANCO!")
        except sqlite3.Error as e:
            print(f"ERRO AO ATUALIZAR CURSO: {e}")

    def excluir_curso(self, id_excluir):
        try:
            sql = """
                DELETE FROM cursos WHERE id = ?
            """
            self.db.cursor.execute(sql, (id_excluir,))
            self.db.conexao.commit()
            print("ID DELETADO COM SUCESSO DA BASE DE DADOS: ")
        except sqlite3.Error as e:
            print(f"ERRO AO DELETAR ID: {e}")
