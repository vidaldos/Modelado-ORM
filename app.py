from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Configuracion de SQLAlchemy
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///biblioteca.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Declaracion para usar SQLAlchemy
db = SQLAlchemy(app)

# Definicion de modelos N - M
libro_genero = db.Table(
    "libro_genero",

    db.Column(
        "libro_id",
        db.Integer,
        db.ForeignKey("libros.id"),
        primary_key=True
    ),

    db.Column(
        "genero_id",
        db.Integer,
        db.ForeignKey("generos.id"),
        primary_key=True
    )
)

# Modelo Autor
class Autor(db.Model):

    __tablename__ = "autores"

    id = db.Column(db.Integer, primary_key=True)

    nombre = db.Column(db.String(100), nullable=False)

    nacionalidad = db.Column(db.String(100), nullable=False)

    # Relacion 1 - N
    libros = db.relationship(
        "Libro",
        back_populates="autor"
    )

    def __repr__(self):
        return f"<Autor: nombre={self.nombre}>"

# Modelo Libro
class Libro(db.Model):

    __tablename__ = "libros"

    id = db.Column(db.Integer, primary_key=True)

    titulo = db.Column(db.String(100), nullable=False)

    anio = db.Column(db.Integer, nullable=False)

    autor_id = db.Column(
        db.Integer,
        db.ForeignKey("autores.id")
    )

    # Relacion con Autor
    autor = db.relationship(
        "Autor",
        back_populates="libros"
    )

    # Relacion N - M
    generos = db.relationship(
        "Genero",
        secondary=libro_genero,
        back_populates="libros"
    )

    def __repr__(self):
        return f"<Libro: titulo={self.titulo}>"

# Modelo Genero
class Genero(db.Model):

    __tablename__ = "generos"

    id = db.Column(db.Integer, primary_key=True)

    nombre = db.Column(db.String(100), nullable=False)

    libros = db.relationship(
        "Libro",
        secondary=libro_genero,
        back_populates="generos"
    )

    def __repr__(self):
        return f"<Genero: nombre={self.nombre}>"

# Inicializar la base de datos
def init_db():

    with app.app_context():

        db.create_all()

        print("Base de datos creada correctamente")

# Insertar registros
def insert_data():

    with app.app_context():

        # Crear autores
        a1 = Autor(
            nombre="Gabriel Garcia Marquez",
            nacionalidad="Colombiano"
        )

        a2 = Autor(
            nombre="Isaac Asimov",
            nacionalidad="Ruso"
        )

        # Crear generos
        g1 = Genero(nombre="Ficcion")
        g2 = Genero(nombre="Ciencia")
        g3 = Genero(nombre="Historia")

        # Crear libros
        l1 = Libro(
            titulo="Cien años de soledad",
            anio=1967,
            autor=a1
        )

        l2 = Libro(
            titulo="Fundacion",
            anio=1951,
            autor=a2
        )

        # Relaciones N - M
        l1.generos.extend([g1, g3])

        l2.generos.extend([g1, g2])

        db.session.add_all([
            a1, a2,
            g1, g2, g3,
            l1, l2
        ])

        db.session.commit()

        print("Datos insertados correctamente")

# Consultas
def query_data():

    with app.app_context():

        print("\nListado de libros")

        libros = Libro.query.all()

        for l in libros:

            print(f"\nLibro: {l.titulo}")

            print(f"Autor: {l.autor.nombre}")

            print("Generos:")

            for g in l.generos:

                print(f" - {g.nombre}")

# Programa principal
if __name__ == "__main__":

    init_db()

    insert_data()

    query_data()