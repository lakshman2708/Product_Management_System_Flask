from flask import Flask, render_template, request, redirect, url_for, flash
from models import ProductModel, db

app = Flask(__name__)
app.secret_key = "mysecret"   # required for flash messages

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///products.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        name = request.form['name']
        description = request.form['description']
        price = float(request.form['price'])
        stock = int(request.form['stock'])
        category = request.form['category']
        brand = request.form['brand']
        rating = float(request.form['rating'])

        new_product = ProductModel(name, description, price, stock, category, brand, rating)
        db.session.add(new_product)
        db.session.commit()
        flash("✅ Product added successfully!", "success")
        return redirect('/')

    return render_template('create.html')

@app.route('/', methods=['GET'])
def RetrieveList():
    products = ProductModel.query.all()
    return render_template('index.html', products=products)

# Update product
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    product = ProductModel.query.get_or_404(id)

    if request.method == 'POST':
        try:
            product.name = request.form.get('name', product.name)
            product.description = request.form.get('description', product.description)
            product.price = float(request.form.get('price', product.price))
            product.stock = int(request.form.get('stock', product.stock))
            product.category = request.form.get('category', product.category)
            product.brand = request.form.get('brand', product.brand)
            product.rating = float(request.form.get('rating', product.rating))

            db.session.commit()
            flash("✏️ Product updated!", "info")
            return redirect(url_for('RetrieveList'))

        except Exception as e:
            print("❌ Update Error:", e)   # will show in terminal
            flash("⚠️ Failed to update product", "danger")
            return redirect(url_for('RetrieveList'))

    return render_template('update.html', product=product)

# Delete product
@app.route('/delete/<int:id>', methods=['GET'])
def delete(id):
    product = ProductModel.query.get_or_404(id)
    db.session.delete(product)
    db.session.commit()
    flash("🗑️ Product deleted!", "danger")
    return redirect(url_for('RetrieveList'))

app.run(host='localhost', port=5000, debug=True)
