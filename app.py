from flask import Flask, render_template, request, flash, redirect, url_for
import redis
import os
import time

app = Flask(__name__)
app.secret_key = 'your-secret-key'

# Fungsi untuk membaca Docker Secret
def get_redis_password():
    try:
        with open('/run/secrets/redis_password', 'r') as f:
            password = f.read().strip()
            print(f"Password loaded from secret: {password[:3]}***")
            return password
    except Exception as e:
        print(f"Failed to read secret: {e}")
        return os.getenv('REDIS_PASSWORD', 'defaultpassword')

# Koneksi ke Redis dengan retry
def get_redis_connection():
    password = get_redis_password()
    max_retries = 5
    for i in range(max_retries):
        try:
            r = redis.Redis(
                host='redis',
                port=6379,
                password=password,
                decode_responses=True,
                socket_connect_timeout=5,
                socket_timeout=5
            )
            # Test koneksi
            r.ping()
            print("Redis connection successful!")
            return r
        except Exception as e:
            print(f"Redis connection attempt {i+1} failed: {e}")
            if i < max_retries - 1:
                time.sleep(2)
            else:
                raise e

@app.route('/')
def index():
    try:
        r = get_redis_connection()
        messages = r.lrange('messages', 0, -1)
        return render_template('index.html', messages=messages, status='Connected to Redis')
    except Exception as e:
        print(f"Error in index route: {e}")
        return render_template('index.html', messages=[], status=f'Redis Error: {str(e)}')

@app.route('/add', methods=['POST'])
def add_message():
    message = request.form.get('message')
    if message:
        try:
            r = get_redis_connection()
            r.lpush('messages', message)
            flash('Pesan berhasil ditambahkan!')
        except Exception as e:
            flash(f'Error: {str(e)}')
    return redirect(url_for('index'))

@app.route('/clear')
def clear_messages():
    try:
        r = get_redis_connection()
        r.delete('messages')
        flash('Semua pesan telah dihapus!')
    except Exception as e:
        flash(f'Error: {str(e)}')
    return redirect(url_for('index'))

@app.route('/health')
def health():
    try:
        r = get_redis_connection()
        return {'status': 'healthy', 'redis': 'connected'}
    except Exception as e:
        return {'status': 'unhealthy', 'error': str(e)}, 500

if __name__ == '__main__':
    print("Starting Flask application...")
    app.run(host='0.0.0.0', port=5000, debug=True)