# Instituto de Cursos

Sistema de gerenciamento de cursos (CRUD completo), desenvolvido em Python como projeto de estudo e portfólio. Disponível em **duas versões**: uma rodando direto no terminal e outra como aplicação web, usando a mesma base de dados e a mesma lógica de negócio.

## Funcionalidades

- **Cadastrar** novos cursos (nome, categoria e carga horária)
- **Listar** todos os cursos cadastrados
- **Atualizar** os dados de um curso existente
- **Excluir** um curso do sistema

Todas as operações possuem validação de dados e tratamento de erros, tanto na entrada do usuário quanto na comunicação com o banco de dados.

## Tecnologias utilizadas

- **Python 3** — linguagem principal do projeto
- **SQLite3** — banco de dados relacional, leve e embutido
- **Flask** — micro framework web, usado na versão navegável do sistema
- **Jinja2** — motor de templates do Flask, usado para gerar as páginas HTML dinamicamente
- **Git/GitHub** — versionamento de código

## Estrutura do projeto

```
instituicao_cursos/
│
├── main.py            # Versão do sistema via terminal (menu interativo)
├── app.py             # Versão do sistema via navegador (Flask)
├── cursos.py          # Classe Cursos, com validação de dados (encapsulamento)
├── curso_dao.py       # Classe responsável pela comunicação com o banco (DAO)
├── database.py        # Classe responsável pela conexão com o SQLite
├── templates/         # Páginas HTML usadas pelo Flask
│   ├── index.html      # Lista os cursos cadastrados
│   ├── cadastrar.html  # Formulário de cadastro
│   └── editar.html     # Formulário de edição
└── instituto.db        # Arquivo do banco de dados SQLite (gerado automaticamente)
```

## Arquitetura

O projeto segue uma separação de responsabilidades:

- **`Cursos`** representa os dados de um curso e garante que eles sejam válidos (não aceita, por exemplo, nome vazio ou carga horária negativa).
- **`CursoDAO`** é o único responsável por conversar com o banco de dados (inserir, listar, atualizar e excluir).
- **`ConexaoBanco`** cuida da conexão com o SQLite.
- **`main.py`** e **`app.py`** são as duas "portas de entrada" do sistema (terminal e web), e ambas usam exatamente as mesmas classes acima, sem duplicar lógica.

## Como rodar o projeto

### Pré-requisitos
- Python 3 instalado
- Flask instalado (apenas para a versão web):
```bash
pip install flask
```

### Versão terminal

```bash
python main.py
```

Um menu interativo será exibido, permitindo cadastrar, listar, atualizar e excluir cursos diretamente no console.

### Versão web (Flask)

```bash
python app.py
```

Depois, acesse no navegador:
```
http://127.0.0.1:5000
```

- Página inicial (`/`): lista todos os cursos cadastrados
- `/cadastrar`: formulário para cadastrar um novo curso
- `/editar/<id>`: formulário para editar um curso existente
- `/excluir/<id>`: exclui o curso correspondente

## Próximos passos

- Relacionamento entre tabelas (ex: alunos matriculados em cursos)
- Autenticação de usuários
- Deploy em um servidor para acesso externo

## Autor

André Pinheiro Leite
