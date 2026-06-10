from flask import Flask, render_template, session, redirect, url_for, request
import sqlite3

app = Flask(__name__)
app.secret_key = 'rahasia_dong'

def get_db_connection():
    conn = sqlite3.connect('shop.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def home():
    conn = get_db_connection()
    products = conn.execute('SELECT * FROM products').fetchall()
    conn.close()
    return render_template('index.html', products=products)

@app.route('/product/<int:id>')
def product_detail(id):
    conn = get_db_connection()
    product = conn.execute('SELECT * FROM products WHERE id = ?', (id,)).fetchone()
    conn.close()
    return render_template('detail.html', product=product)

# Keranjang akan menyusul minggu depan
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
