from flask import Flask
from pathlib import Path
from models import db, Categoria, Livro

def criar_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "hermione"
    pasta_projeto = Path(__file__).resolve().parent
    pasta_database = pasta_projeto / "database"
    pasta_database.mkdir(exist_ok=True)
    caminho_banco = pasta_database / "biblioteca.db"
    app.config["SQLALCHEMY_DATABASE_URI"] = (
        f"sqlite:///{caminho_banco.as_posix()}"
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    db.init_app(app)
    with app.app_context():
        db.create_all()
    from routes import bp
    app.register_blueprint(bp)
    return app
app = criar_app()
if __name__ == "__main__":
    app.run(debug=True)




