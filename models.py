from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()

class ProductModel(db.Model):
    __tablename__ = 'products'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)       # Product name
    description = db.Column(db.Text, nullable=True)        # Detailed description
    price = db.Column(db.Float, nullable=False)            # Product price
    stock = db.Column(db.Integer, nullable=False)          # Available quantity
    category = db.Column(db.String(50), nullable=False)    # Category (e.g. electronics, clothing)
    brand = db.Column(db.String(50), nullable=True)        # Brand name
    rating = db.Column(db.Float, default=0.0)              # Customer rating (0.0 - 5.0)

    def __init__(self, name, description, price, stock, category, brand, rating=0.0):
        self.name = name
        self.description = description
        self.price = price
        self.stock = stock
        self.category = category
        self.brand = brand
        self.rating = rating

        def __repr__(self):
            return f"<Product {self.name} - ${self.price}>"
