from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    price = db.Column(db.Float, nullable=False)

    def to_dict(self):
        return {"id": self.id, "name": self.name, "price": self.price}


def seed_products():
    if db.session.execute(db.select(Product)).first():
        return
    db.session.add_all(
        [
            Product(name="Keyboard", price=49.99),
            Product(name="Mouse", price=19.99),
            Product(name="Monitor", price=199.00),
        ]
    )
    db.session.commit()
