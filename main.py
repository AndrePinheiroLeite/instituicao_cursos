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
            print("=======PARA ATUALIZAR ALGUM CURSO DIGITE 3=================")
            print("============================================================")
            print("\n")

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
                    print("NENHUM CURSO CADASTRADO! ")
                else:
                    for curso in cursos:
                        print(curso)
        
            elif opcao == 3:
                cursos = curso_dao.listar_todos()
                if not cursos:
                    print("NENHUM CURSO CADASTRADO! ")
                    continue 
                else:
                    for curso in cursos:
                        print(curso)
                try:
                    id_verificador = int(input("Digite o numero do id para alterar: "))
                except ValueError as e:
                    print(f"DIGITE APENAS NÚMEROS QUE INDICA O ID: {e} ")
                    continue
                for curso in cursos:
                    if curso.id == id_verificador:
                        print(f"OPÇÃO: {curso.id}, CURSO ENCONTRADO! ")
                        novo_curso = input("DIGITE O NOME DO NOVO CURSO: ")
                        nova_categoria =input("DIGITE A NOVA CATEGORIA: ")

                        while True:
                            try:
                                nova_carga_horaria = int(input("DIGITE A NOVA CARGA HORARIA EX(20, 50 200....): "))
                                break
                            except ValueError as e:
                                print(f"CARGA HORARIA SÓ PERMITE NÚMEROS: {e}")    
                        try:
                            novo = Cursos(novo_curso,nova_categoria,nova_carga_horaria,id=curso.id)
                        except ValueError as e:
                            print(f"Erro: {e}")
                            break #sai do for sem atualizar, já que os dados são inválidos

                        curso_dao.atualizar_curso(novo)
                        print("Curso atualizado com sucesso! ")
                        break
                else:
                    print("ID NÃO ENCONTRADO!: ")
                    continue
        

            elif opcao == 0:
                print("Você escolheu a opção 0, sair!...")
                break
            else:
                print("Você precisa escolher uma das opção de (ex: 1, 2, 5.....)")
            

    finally:
        db.fechar() 

if __name__ == "__main__":
    menu()#fecha menu