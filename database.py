import sqlite3

from services import scoring

from werkzeug.security import generate_password_hash, check_password_hash

DATABASE = "besmartdesi.db"


def connect():
    return sqlite3.connect(DATABASE)


def create_table():

    conn = connect()

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products(

        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        category TEXT,
        cost_price REAL,
        selling_price REAL,
        profit REAL,
        margin REAL

    )
    """)

    conn.commit()
    conn.close()



def add_product(name, category, cost, selling):
    
    profit = scoring.calculate_profit(
        cost,
        selling,
        0
    )


    margin = scoring.calculate_margin(
        cost,
        selling,
        0
    )


    score = scoring.calculate_opportunity_score(
        profit,
        margin,
        selling
    )


    print(f"Profit Margin: {margin}%")
    print(f"Opportunity Score: {score}")


    conn = connect()

    cursor = conn.cursor()


    cursor.execute("""
    INSERT INTO products
    (name, category, cost_price, selling_price, profit, margin, opportunity_score)

    VALUES (?,?,?,?,?,?,?)

    """,
    (
        name,
        category,
        cost,
        selling,
        profit,
        margin,
        score
    ))


    conn.commit()

    conn.close()


def get_products(search="", sort=""):
    
    conn = connect()

    cursor = conn.cursor()

    query = """
    SELECT *
    FROM products
    WHERE name LIKE ? OR category LIKE ?
    """

    params = (
        f"%{search}%",
        f"%{search}%"
    )

    if sort == "profit":
        query += " ORDER BY profit DESC"

    elif sort == "margin":
        query += " ORDER BY margin DESC"

    elif sort == "score":
        query += " ORDER BY score DESC"

    elif sort == "latest":
        query += " ORDER BY id DESC"

    else:
        query += " ORDER BY id DESC"

    cursor.execute(query, params)

    products = cursor.fetchall()

    conn.close()

    updated_products = []

    for product in products:

        score = product[7]

        recommendation = scoring.get_recommendation(score)

        updated_products.append(
            product + (recommendation,)
        )

    return updated_products



def delete_product(product_id):

    conn = connect()

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM products WHERE id=?",
        (product_id,)
    )

    conn.commit()

    conn.close()


def update_product(product_id, name, category, cost, selling):
    
    profit = scoring.calculate_profit(
        cost,
        selling,
        0
    )


    margin = scoring.calculate_margin(
        cost,
        selling,
        0
    )

    score = scoring.calculate_opportunity_score(
       profit,
       margin,
       selling
   )

    conn = connect()

    cursor = conn.cursor()

    cursor.execute("""
UPDATE products

SET name=?,
    category=?,
    cost_price=?,
    selling_price=?,
    profit=?,
    margin=?,
    opportunity_score=?

WHERE id=?

    """,
    (
        name,
        category,
        cost,
        selling,
        profit,
        margin,
        score,
        product_id
    ))


    conn.commit()

    conn.close()



def get_dashboard_data():

    conn = connect()

    cursor = conn.cursor()


    cursor.execute("""
    SELECT

    COUNT(*),
    SUM(cost_price),
    SUM(selling_price),
    SUM(profit)

    FROM products

    """)


    data = cursor.fetchone()

    conn.close()


    if data[0] is None:

        return (0,0,0,0)


    return data

def create_users_table():
    
    conn = connect()

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(

        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT

    )
    """)

    conn.commit()

    conn.close()

def create_user(username, password):
    
    conn = connect()

    cursor = conn.cursor()

    hashed_password = generate_password_hash(password)


    cursor.execute("""
    INSERT INTO users(username,password)

    VALUES(?,?)

    """,
    (username, hashed_password))


    conn.commit()

    conn.close()

def check_user(username,password):
    
    conn = connect()

    cursor = conn.cursor()


    cursor.execute(
        "SELECT * FROM users WHERE username=?",
        (username,)
    )


    user = cursor.fetchone()

    conn.close()


    if user:

        if check_password_hash(
            user[2],
            password
        ):

            return user


    return None

def get_product(product_id):
    
    conn = connect()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM products WHERE id=?",
        (product_id,)
    )

    product = cursor.fetchone()

    conn.close()

    return product
