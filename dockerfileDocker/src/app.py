from flask import Flask
import mysql.connector
import os

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host=os.environ.get('DB_HOST', 'db'),
        user=os.environ.get('DB_USER', 'user'),
        password=os.environ.get('DB_PASSWORD', 'password'),
        database=os.environ.get('DB_NAME', 'hola_mundo')
    )

@app.route('/')
def hello():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT mensaje FROM mensajes ORDER BY id DESC LIMIT 1")
        row = cursor.fetchone()
        cursor.execute("SELECT NOW()")
        db_time = cursor.fetchone()[0]
        cursor.close()
        conn.close()
        mensaje = row[0] if row else "Sin mensajes"
        return f"""
        <h1>Hola Mundo!</h1>
        <p>Mensaje desde la BD: <strong>{mensaje}</strong></p>
        <p>Hora del servidor BD: {db_time}</p>
        """
    except Exception as e:
        return f"""
        <h1>Hola Mundo!</h1>
        <p>Error conectando a la BD: {e}</p>
        """

@app.route('/health')
def health():
    return "OK"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
