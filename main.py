from curso_dao import CursoDAO
from database import ConexaoBanco
from cursos import Cursos


def menu():#Abre menu
    db = ConexaoBanco()
    db.conectar()
    db.criar_tabelas()
    curso_dao = CursoDAO(db)

    try:
        while True:
          
            print("======= MENU PARA CADASTRO DIGITE UMA DAS OPÇÃO: ========= ")
            print("========PARA SAIR DIGITE OPÇÃO 0: =========================")
            print("======= PARA CADASTRAR UM CURSO DIGITE OPÇÃO 1:=========== ") 
            print("=======PARA VER TODOS OS CURSOS CADASTRADOS OPÇÃO 2:=======")
            print("============================================================")
            print("")

            try:  
                opcao = int(input("Digite uma das opção: "))
            except ValueError as e:
                print(f"Erro: opção inválida({e})")
                continue
                    
            if opcao == 1:
                nome_curso = input("Digite o nome do curso: ")
                categoria = input("Qual é a categoria do curso: ")

                while True:
                    try:
                        carga_horaria = int(input("Carga horaria (ex: 30, 40): "))
                        break
                    except ValueError as e:
                        print(f"Digite apenas números: {e}")

                curso = None
                try:    
                    curso = Cursos(nome_curso,categoria,carga_horaria)
                except ValueError as e:
                    print(f"Erro: {e}")

                if curso:
                    curso_dao.salvar_curso(curso)

            elif opcao == 2:
                cursos = curso_dao.listar_todos()
                if not cursos:
                    print("CURSO NÃO CADASTRADO! ")
                else:
                    for curso in cursos:
                        print(curso)

            elif opcao == 0:
                print("Você escolheu a opção 0, sair!...")
                break
            else:
                print("Você precisa escolher uma das opção de (ex: 1, 2, 5.....)")
            

    finally:
        db.fechar() 

if __name__ == "__main__":
    menu()#fecha menu