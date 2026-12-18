from datetime import date
from flask import Blueprint, render_template, request, redirect, url_for, flash
from models import db, Categoria, Livro

bp = Blueprint("main", __name__)
@bp.route("/")
def index():
    total_book = Livro.query.count()
    total_categorias = Categoria.query.count()
    book_atuais = Livro.query.order_by(Livro.id.desc()).limit(5).all()
    return render_template(
        "index.html",
        total_book=total_book,
        total_categorias=total_categorias,
        book_atuais=book_atuais
    )

@bp.route("/livros")
def livros():
    procurar = request.args.get("pesquisa", "").strip()
    categoria_id = request.args.get("categoria", "")
    consulta = Livro.query
    if procurar:
        consulta = consulta.filter(
            Livro.titulo.ilike(f"%{procurar}%")
        )
    if categoria_id:
        consulta = consulta.filter(
            Livro.categoria_id == categoria_id
        )
    lista_livros = consulta.order_by(Livro.titulo).all()
    categorias = Categoria.query.order_by(Categoria.nome).all()
    return render_template(
        "livros.html",
        book=lista_livros,
        categorias=categorias,
        procurar=procurar,
        categoria_selecionada=categoria_id
    )

@bp.route("/livros/cadastrar", methods=["GET", "POST"])
def cadastrar_livro():
    categorias = Categoria.query.order_by(Categoria.nome).all()
    if request.method == "POST":
        titulo = request.form.get("titulo", "").strip()
        autor = request.form.get("autor", "").strip()
        isbn = request.form.get("isbn", "").strip()
        ano = request.form.get("ano_publicacao", "").strip()
        categoria_id = request.form.get("categoria_id", "").strip()
        if not titulo or not autor or not isbn or not ano or not categoria_id:
            flash("Preencha todos os campos obrigatórios.", "erro")
            return render_template("cadastrar_livro.html", categorias=categorias)
        try:
            ano_publicacao = int(ano)
        except ValueError:
            flash("Informe um ano de publicação válido.", "erro")
            return render_template("cadastrar_livro.html", categorias=categorias)
        if ano_publicacao < 1 or ano_publicacao > date.today().year:
            flash("O ano de publicação é inválido.", "erro")
            return render_template("cadastrar_livro.html", categorias=categorias)
        categoria = db.session.get(Categoria, categoria_id)
        if not categoria:
            flash("Selecione uma categoria válida.", "erro")
            return render_template("cadastrar_livro.html", categorias=categorias)
        if Livro.query.filter_by(isbn=isbn).first():
            flash("Já existe um livro cadastrado com esse ISBN.", "erro")
            return render_template("cadastrar_livro.html", categorias=categorias)
        novo_livro = Livro(
            titulo=titulo,
            autor=autor,
            isbn=isbn,
            ano_publicacao=ano_publicacao,
            categoria_id=categoria.id
        )
        db.session.add(novo_livro)
        db.session.commit()
        flash("Livro cadastrado com sucesso!", "sucesso")
        return redirect(url_for("main.livros"))
    return render_template("cadastrar_livro.html", categorias=categorias)

@bp.route("/livros/editar/<int:id>", methods=["GET", "POST"])
def editar_livro(id):
    livro = db.get_or_404(Livro, id)
    categorias = Categoria.query.order_by(Categoria.nome).all()
    if request.method == "POST":
        titulo = request.form.get("titulo", "").strip()
        autor = request.form.get("autor", "").strip()
        isbn = request.form.get("isbn", "").strip()
        ano = request.form.get("ano_publicacao", "").strip()
        categoria_id = request.form.get("categoria_id", "").strip()
        if not titulo or not autor or not isbn or not ano or not categoria_id:
            flash("Preencha todos os campos obrigatórios.", "erro")
            return render_template("editar_livro.html", livro=livro, categorias=categorias)
        try:
            ano_publicacao = int(ano)
        except ValueError:
            flash("Informe um ano de publicação válido.", "erro")
            return render_template("editar_livro.html", livro=livro, categorias=categorias)
        if ano_publicacao < 1 or ano_publicacao > date.today().year:
            flash("O ano de publicação é inválido.", "erro")
            return render_template("editar_livro.html", livro=livro, categorias=categorias)
        categoria = db.session.get(Categoria, categoria_id)
        if not categoria:
            flash("Selecione uma categoria válida.", "erro")
            return render_template("editar_livro.html", livro=livro, categorias=categorias)
        isbn_existente = Livro.query.filter(
            Livro.isbn == isbn,
            Livro.id != livro.id
        ).first()
        if isbn_existente:
            flash("Esse ISBN já está cadastrado em outro livro.", "erro")
            return render_template("editar_livro.html", livro=livro, categorias=categorias)
        livro.titulo = titulo
        livro.autor = autor
        livro.isbn = isbn
        livro.ano_publicacao = ano_publicacao
        livro.categoria_id = categoria.id
        db.session.commit()
        flash("Livro atualizado com sucesso!", "sucesso")
        return redirect(url_for("main.livros"))
    return render_template("editar_livro.html", livro=livro, categorias=categorias)

@bp.route("/livros/excluir/<int:id>", methods=["POST"])
def excluir_livro(id):
    livro = db.get_or_404(Livro, id)
    db.session.delete(livro)
    db.session.commit()
    flash("Livro excluído com sucesso!", "sucesso")
    return redirect(url_for("main.livros"))

@bp.route("/categorias", methods=["GET", "POST"])
def categorias():
    if request.method == "POST":
        nome = request.form.get("nome", "").strip()
        descricao = request.form.get("descricao", "").strip()
        if not nome:
            flash("Informe o nome da categoria.", "erro")
        elif Categoria.query.filter(
            db.func.lower(Categoria.nome) == nome.lower()
        ).first():
            flash("Essa categoria já está cadastrada.", "erro")
        else:
            nova_categoria = Categoria(
                nome=nome,
                descricao=descricao or None
            )
            db.session.add(nova_categoria)
            db.session.commit()
            flash("Categoria cadastrada com sucesso!", "sucesso")
            return redirect(url_for("main.categorias"))
    lista_categorias = Categoria.query.order_by(Categoria.nome).all()
    return render_template(
        "categorias.html",
        categorias=lista_categorias
    )





