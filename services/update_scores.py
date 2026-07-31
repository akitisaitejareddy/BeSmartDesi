import sqlite3
import scoring

DATABASE = "besmartdesi.db"


conn = sqlite3.connect(DATABASE)

cursor = conn.cursor()


cursor.execute("""
SELECT 
id,
profit,
margin,
selling_price
FROM products
""")


products = cursor.fetchall()


for product in products:

    product_id = product[0]
    profit = product[1]
    margin = product[2]
    selling_price = product[3]


    score = scoring.calculate_opportunity_score(
        profit,
        margin,
        selling_price
    )


    cursor.execute("""
    UPDATE products

    SET opportunity_score=?

    WHERE id=?

    """,
    (
        score,
        product_id
    ))


conn.commit()

conn.close()


print("Opportunity scores updated successfully")