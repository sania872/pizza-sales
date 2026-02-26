from flask import Flask, render_template, jsonify, request
import mysql.connector

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="@Simran12",  # <-- replace
        database="pizza_sales_dbb"
    )

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get_data')
def get_data():
    filter_type = request.args.get('filter', 'all')  # daily, weekly, monthly, all

    date_condition = ""
    if filter_type == "daily":
        date_condition = "WHERE orders.date = CURDATE()"
    elif filter_type == "weekly":
        date_condition = "WHERE YEARWEEK(orders.date,1) = YEARWEEK(CURDATE(),1)"
    elif filter_type == "monthly":
        date_condition = "WHERE MONTH(orders.date) = MONTH(CURDATE()) AND YEAR(orders.date) = YEAR(CURDATE())"

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # Total orders
    cursor.execute(f"SELECT COUNT(order_id) AS total_orders FROM orders {date_condition}")
    total_orders = cursor.fetchone()['total_orders']

    # Total revenue
    cursor.execute(f"""
        SELECT ROUND(SUM(order_details.quantity * pizzas.price),2) AS total_revenue
        FROM order_details
        INNER JOIN orders ON order_details.order_id = orders.order_id
        INNER JOIN pizzas ON order_details.pizza_id = pizzas.pizza_id
        {date_condition};
    """)
    total_revenue = cursor.fetchone()['total_revenue']

    # Highest-priced pizza
    cursor.execute(f"""
        SELECT pizza_types.name, pizzas.size, pizzas.price
        FROM pizzas
        INNER JOIN pizza_types ON pizzas.pizza_type_id = pizza_types.pizza_type_id
        INNER JOIN order_details ON pizzas.pizza_id = order_details.pizza_id
        INNER JOIN orders ON order_details.order_id = orders.order_id
        {date_condition}
        ORDER BY pizzas.price DESC
        LIMIT 1;
    """)
    highest_pizza = cursor.fetchone()

    # Most common pizza size
    cursor.execute(f"""
        SELECT pizzas.size, COUNT(order_details.order_details_id) AS order_count
        FROM pizzas
        INNER JOIN order_details ON pizzas.pizza_id = order_details.pizza_id
        INNER JOIN orders ON order_details.order_id = orders.order_id
        {date_condition}
        GROUP BY pizzas.size
        ORDER BY order_count DESC
        LIMIT 1;
    """)
    common_size = cursor.fetchone()

    # Top 5 pizzas
    cursor.execute(f"""
        SELECT pizza_types.name, SUM(order_details.quantity) AS total_ordered
        FROM pizza_types
        INNER JOIN pizzas ON pizza_types.pizza_type_id = pizzas.pizza_type_id
        INNER JOIN order_details ON pizzas.pizza_id = order_details.pizza_id
        INNER JOIN orders ON order_details.order_id = orders.order_id
        {date_condition}
        GROUP BY pizza_types.name
        ORDER BY total_ordered DESC
        LIMIT 5;
    """)
    top_pizzas = cursor.fetchall()

    conn.close()

    return jsonify({
        "total_orders": total_orders,
        "total_revenue": total_revenue,
        "highest_pizza": highest_pizza,
        "common_size": common_size,
        "top_pizzas": top_pizzas
    })

if __name__ == "__main__":
    app.run(debug=True)

