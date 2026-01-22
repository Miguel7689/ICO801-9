from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello, World!"

if __name__ == '__main__':
    app.run(debug=True)

@app.route('/index')
def index():
    return render_template('index.html')

@app.route('/alumnos')
def index():
    return render_template('alumnos.html')

@app.route('/usuarios')
def index():
    return render_template('usuarios.html')
