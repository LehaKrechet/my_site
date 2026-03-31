from flask import Flask, render_template, jsonify, request
import datetime

app = Flask(__name__)

@app.route('/')
def index():
    # Определяем протокол (http/https)
    if request.headers.get('X-Forwarded-Proto') == 'https':
        protocol = 'https'
    else:
        protocol = 'http'
    
    return render_template('index.html', protocol=protocol)

@app.route('/api/time')
def get_time():
    return jsonify({
        'time': datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'status': 'ok',
        'protocol': request.headers.get('X-Forwarded-Proto', 'http')
    })

@app.route('/api/hello/<name>')
def hello(name):
    return jsonify({
        'message': f'Hello, {name}!',
        'status': 'ok'
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)