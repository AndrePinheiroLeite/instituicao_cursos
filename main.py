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
            print("========PARA SAIR DIGITE OPÇÃO 0:=========================")
            print("======= PARA CADASTRAR UM CURSO DIGITE OPÇÃO 1:=========== ") 
            print("=======PARA VER TODOS OS CURSOS CADASTRADOS OPÇÃO 2:=======")
            print("=======PARA ATUALIZAR ALGUM CURSO DIGITE 3:=================")
            print("=======PARA DELETAR(EXCLUIR) ALGUM CURSO DIGITE 4:==========")
            print("============================================================")
            print("\n")

            try:  
                opcao = int(input("Digite uma das opção: "))
            except ValueError as e:
                print(f"Erro: opção inválida({e})")
                continue
                    
            if opcao == 1:#OPÇÃO 1, CADASTRA O CURSO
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

            elif opcao == 2:#OPÇÃO 2, LISTAR TODOS OS CURSOS CADASTRADO!
                cursos = curso_dao.listar_todos()
                if not cursos:
                    print("NENHUM CURSO CADASTRADO! ")
                else:
                    for curso in cursos:
                        print(curso)

   #======================= COMEÇO DA OPÇÃO 3: ==========================================   
            elif opcao == 3:#OPÇÃO 3, ATUALIZA OS DADOS 
                cursos = curso_dao.listar_todos()#TRÁS TODOS OS CURSOS CADASTRADOS DO BANCO E COLOCA DENTRO DA VARIAVEL (LISTA) CURSOS   
                if not cursos:#TESTA SE TEM ALGUM CURSO CADASTRADO NO BANCO 
                    print("NENHUM CURSO CADASTRADO! ")#SE TIVER VAZIO VAI MOSTRAR ESSA MENSAGEM
                    continue #VOLTA PARA O INÍCIO DO WHILE DO MENU, MOSTRANDO AS OPÇÕES DE NOVO
                else:#SENÃO
                    for curso in cursos:#VAI PERCORRER TODOS OS CURSOS CADASTRADOS
                        print(curso)#MOSTRANDO UM POR UM 
                try:
                    id_verificador = int(input("Digite o numero do id para alterar: "))#PEGA O NUMERO QUE O USUARIO DIGITOU
                except ValueError as e:#TRATA O ERRO CASO ALGUÉM DIGITE LETRAS
                    print(f"DIGITE APENAS NÚMEROS QUE INDICA O ID: {e} ")#MOSTRA A MENSAGEM CASO DIGITE LETRAS
                    continue#VOLTA PARA O INÍCIO DO WHILE DO MENU
                for curso in cursos:#PERCORRE CADA CURSO CADASTRADO PARA PROCURAR O ID
                    if curso.id == id_verificador:#TESTA SE O ID É O MESMO QUE O USUARIO DIGITOU
                        print(f"OPÇÃO: {curso.id}, CURSO ENCONTRADO! ")#AVISA QUE O CURSO FOI ENCONTRADO
                        novo_curso = input("DIGITE O NOME DO NOVO CURSO: ")#PEGA O NOME DO NOVO CURSO
                        nova_categoria =input("DIGITE A NOVA CATEGORIA: ")#PEGA O NOME DA NOVA CATEGORIA

                        while True:#ENQUANTO FOR VERDADE
                            try:#TESTA UM CÓDIGO QUE PODE GERAR ERRO (EXCEÇÃO)
                                nova_carga_horaria = int(input("DIGITE A NOVA CARGA HORARIA EX(20, 50 200....): "))#PEGA O NÚMERO QUE O USUARIO DIGITOU E GUARDA NA VARIAVEL
                                break#SAI DESSE WHILE PORQUE O NÚMERO FOI VÁLIDO
                            except ValueError as e:#CASO DIGITE LETRAS, TRATA O ERRO
                                print(f"CARGA HORARIA SÓ PERMITE NÚMEROS: {e}")#MOSTRA ESSA MENSAGEM CASO TENHA DIGITADO LETRAS    
                        try:
                            novo = Cursos(novo_curso,nova_categoria,nova_carga_horaria,id=curso.id)#CRIA O OBJETO COM OS DADOS NOVOS E O MESMO ID DO CURSO ANTIGO
                        except ValueError as e:#CASO ALGUM DADO SEJA INVÁLIDO (VALIDAÇÃO DOS SETTERS)
                            print(f"Erro: {e}")#MOSTRA A MENSAGEM DE ERRO 
                            break #SAI DO FOR SEM ATUALIZAR, JÁ QUE OS DADOS SÃO INVÁLIDOS

                        curso_dao.atualizar_curso(novo)#CHAMA O MÉTODO ATUALIZAR_CURSO DO CURSO_DAO, PASSANDO O OBJETO NOVO
                        print("Curso atualizado com sucesso! ")#TUDO DEU CERTO, MOSTRA ESSA MENSAGEM 
                        break#SAI DO FOR, POIS O CURSO JÁ FOI ENCONTRADO E ATUALIZADO
                else:#SE O FOR TERMINOU SEM ACHAR O ID (SEM O BREAK ACIMA)
                    print("ID NÃO ENCONTRADO!: ")#MOSTRA ESSA MENSAGEM 
                    continue#VOLTA PARA O INÍCIO DO WHILE DO MENU
#============================ FINAL DO MENU 3 ===================================================

            elif opcao == 4:
                cursos = curso_dao.listar_todos()
                if not cursos:#TESTA SE TEM ALGUM CURSO CADASTRADO NO BANCO 
                    print("NENHUM CURSO CADASTRADO! ")#SE TIVER VAZIO VAI MOSTRAR ESSA MENSAGEM
                    continue #VOLTA PARA O INÍCIO DO WHILE DO MENU, MOSTRANDO AS OPÇÕES DE NOVO
                else:#SENÃO
                    for curso in cursos:#VAI PERCORRER TODOS OS CURSOS CADASTRADOS
                        print(curso)#MOSTRANDO UM POR UM 
                try:
                    id_deletar = int(input("DIGITE UM ID DE CURSO PARA DELETAR: "))
                except ValueError as e:
                    print("NUMERO DE ID INVÁLIDO!")
                    continue
                print(f"ID SELECIONADO: {id_deletar}")
                for curso in cursos:
                    if curso.id == id_deletar:
                        print(f"ID: {id_deletar}, ENCONTRADO!")

                        while True:
                            confimador = input("TEM CERTEZA QUE QUER DELETAR DIGITE S/N").strip().lower()
                            if(confimador == "s"):
                                curso_dao.excluir_curso(curso.id)
                                print("CURSO EXCLUÍDO COM SUCESSO:")
                                break#ESSE BREAK SAI DO WHILE
                            elif confimador == "n":
                                print("EXCLUSÃO CANCELADA COM SUCESSO!")
                                break
                            else:
                                print("DIGITE APENAS S ou N!")
                        break#ESTE AQUI SAI DO FOR (FICA FORA DO WHILE, ALINHADO COM ELE)
                else:
                    print("ID NÃO ENCONTRADO! ")
                    continue

            elif opcao == 0:#OPÇÃO 0, SAIR DO PROGRAMA!
                print("Você escolheu a opção 0, sair!...")
                break
            else:#CASO DIGITE NENHUMA DAS OPÇÃO
                print("Você precisa escolher uma das opção de (ex: 1, 2, 5.....)")
                break

    finally:
        db.fechar() #FECHA O BANCO COM SEGURANÇA

if __name__ == "__main__":
    menu()#fecha menu