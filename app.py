from flask import Flask, render_template, request, redirect, session

import database

from services import scoring

from werkzeug.security import generate_password_hash, check_password_hash

from models import db
from models.user import User
from models.product import Product


app = Flask(__name__)

app.secret_key = "besmartdesi-secret-key"


app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///besmartdesi_new.db"

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False


db.init_app(app)



def login_required():

    if "user" not in session:

        return False

    return True



with app.app_context():

    db.create_all()



@app.route("/register", methods=["GET","POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]

        password = request.form["password"]


        hashed_password = generate_password_hash(password)


        user = User(
            username=username,
            password_hash=hashed_password
        )


        db.session.add(user)

        db.session.commit()


        return redirect("/login")


    return render_template("register.html")



@app.route("/login", methods=["GET","POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]

        password = request.form["password"]


        user = User.query.filter_by(
            username=username
        ).first()


        if user and check_password_hash(
            user.password_hash,
            password
        ):

            session["user"] = user.username

            return redirect("/")


        else:

            return "Invalid username or password"



    return render_template("login.html")



@app.route("/")
def home():

    if not login_required():

        return redirect("/login")


    search = request.args.get("search", "")

    sort = request.args.get("sort", "")


    products = database.get_products(
        search,
        sort
    )


    dashboard = database.get_dashboard_data()


    return render_template(
        "index.html",
        products=products,
        dashboard=dashboard,
        search=search,
        sort=sort
    )



@app.route("/logout")
def logout():

    session.pop("user", None)

    return redirect("/login")



@app.route("/add", methods=["GET","POST"])
def add_product():

    if not login_required():

        return redirect("/login")


    if request.method == "POST":

        name = request.form["name"]

        category = request.form["category"]

        cost = float(request.form["cost"])

        selling = float(request.form["selling"])


        database.add_product(
            name,
            category,
            cost,
            selling
        )


        return redirect("/")


    return render_template(
        "add_product.html"
    )



@app.route("/delete/<int:id>")
def delete_product(id):

    if not login_required():

        return redirect("/login")


    database.delete_product(id)


    return redirect("/")



@app.route("/edit/<int:id>", methods=["GET","POST"])
def edit_product(id):

    if not login_required():

        return redirect("/login")


    product = database.get_product(id)


    if request.method == "POST":

        name = request.form["name"]

        category = request.form["category"]

        cost = float(request.form["cost"])

        selling = float(request.form["selling"])


        database.update_product(
            id,
            name,
            category,
            cost,
            selling
        )


        return redirect("/")


    return render_template(
        "edit_product.html",
        product=product
    )



@app.route("/product/<int:id>")
def product_details(id):

    if not login_required():

        return redirect("/login")


    product = database.get_product(id)


    if product is None:

        return "Product not found"


    recommendation = scoring.get_recommendation(product[7])


    return render_template(
        "product_details.html",
        product=product,
        recommendation=recommendation
    )



if __name__ == "__main__":

    app.run(debug=True)