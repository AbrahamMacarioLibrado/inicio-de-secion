from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'clave_secreta'

failed_attempts = 0

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['POST'])
def login():
    global failed_attempts
    

    if failed_attempts >= 3:
        return redirect(url_for('error_page'))
    
    usuario = request.form['usuario']
    password = request.form['password']


    usuario = usuario.lower()
    password = password.lower()


    if usuario == 'pepe' and password == '123':

        failed_attempts = 0
        session['usuario'] = usuario
        return redirect(url_for('dashboard'))
    else:

        failed_attempts += 1
        attempts_remaining = 3 - failed_attempts
        
        if failed_attempts >= 3:
            return redirect(url_for('error_page'))
        else:
            return render_template('index.html', 
                                 error="Usuario o contraseña incorrectos", 
                                 attempts=failed_attempts)

@app.route('/dashboard')
def dashboard():
    if 'usuario' in session:
        return render_template('dashboard.html', usuario=session['usuario'])
    return redirect(url_for('index'))

@app.route('/logout', methods=['POST'])
def logout():
    session.pop('usuario', None)
    return redirect(url_for('index'))

@app.route('/error')
def error_page():
    return render_template('error.html')

@app.route('/reset-attempts', methods=['POST'])
def reset_attempts():
    global failed_attempts
    failed_attempts = 0
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)