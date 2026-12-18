# Biblioteca
## Sobre o projeto
Sistema web vai cadastrar, pesquisar e gerenciar livros e categorias da biblioteca.
## Tecnologias
- Python
- FlaskF
- Flask-SQLAlchemy
- SQLite
- HTML 
- CSS.
## Funcionalidades
- Cadastro, listagem, edição e exclusão de livros.
- Cadastro e listagem de categorias.
- Pesquisa por título e filtro por categoria.
- Resumo da quantidade de livros e categorias.
## Banco de dados
- **Categorias:** id (PK), nome e descrição.
- **Livros:** id (PK), título, autor, ISBN, ano de publicação e categoria_id (FK).
- **Relacionamento:** uma categoria pode possuir vários livros (1:N).
## Regras de negócio:
- Os campos são orbigatórios não podem ficar vazios, inclusive com os espaços.
- ISBN e nome de categoria não podem ser repetidos no sistema.
- O ano deve ser válido e não pode ser futuro.
- Todo o livro deve ser cadastrado a uma categoria existente.
## Como executar
1. Criar ambiente: `python -m venv venv`
2. Ativar no Windows: `.\venv\Scripts\activate`
3. Instalar dependências: `pip install -r requirements.txt`
4. Criar e preencher o banco: `python init_db.py`
5. Iniciar o sistema: `python app.py`
6. Acessar: http://127.0.0.1:5000
## Banco de dados e demonstração
O banco `biblioteca.db` fica na pasta `database` e o `init_db.py` cria as tabelas e insere dados de exemplo.
## Documentação e testes
O dossiê técnico apresenta DER, modelo relacional, dicionário de dados, regras, fluxos válidos e inválidos, consultas, testes e evidências.
## Integrantes
- Andreza Pereira da Silva
- Jhaelson Cauan de Souza Matias
- Iarley de Lucena Rodrigues dos Santos
- Júlio César Amaral.
## Considerações finais do projeto:
O projeto utlizar os conhecimentos de programação web, banco de dados, validações e operações CRUD.




