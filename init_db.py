from app import app
from models import db, Categoria, Livro

def iniciar_banco():
    with app.app_context():
        db.create_all()
        if Categoria.query.count() == 0:
            categorias = [
                Categoria(
                    nome="Romance",
                    descricao="Livros do gênero romance.."
                ),
                Categoria(
                    nome="Fantasia",
                    descricao="Livros com com um mundo imaginário."
                ),
                Categoria(
                    nome="Aventura",
                    descricao="Livros com histórias interessantes de aventura."
                ),
                Categoria(
                    nome="Mistério",
                    descricao="Livros com histórias de investigação."
                )
            ]
            db.session.add_all(categorias)
            db.session.commit()
        if Livro.query.count() == 0:
            romance = Categoria.query.filter_by(nome="Romance").first()
            fantasia = Categoria.query.filter_by(nome="Fantasia").first()
            livros = [
                Livro(
                    titulo="Para todos os garotos que já amei",
                    autor="Jenny Han",
                    isbn="9780141439518",
                    ano_publicacao=2014,
                    categoria_id=romance.id
                ),
                Livro(
                    titulo="Harry Potter e a Pedra Filosofal",
                    autor="J. K. Rowling",
                    isbn="9788532530783",
                    ano_publicacao=1997,
                    categoria_id=fantasia.id
                )
            ]
            db.session.add_all(livros)
            db.session.commit()
        print("Banco de dados foi criado com sucesso!")
if __name__ == "__main__":
    iniciar_banco()



    