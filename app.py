from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime 


app = Flask(__name__)
app.secret_key = '90908520'

@app.route('/')
def index():
    return redirect(url_for('login'))

@app.route('/home')
def home():
    return render_template('home.html')


@app.route('/registrar', methods=['GET', 'POST'])
def registrar():
    if request.method == 'POST':
        matricula = request.form['matricula']
        nome = request.form['nome']
        email = request.form['email']
        senha = request.form['senha']
        with open ('registros.txt', 'r', encoding='utf-8') as f:
            registros = f.readlines()
            for linha in registros:
                if linha.startswith(f'{matricula},'):
                    flash('Erro: Matrícula já registrada.', 'Error')
                    return redirect(url_for('login'))
        with open ('registros.txt', 'a', encoding= 'utf-8') as f:
            f.write(f'{matricula}, {nome}, {email}, {senha}\n')

        flash('Registro efetuado com Sucesso!', 'Success')

        return redirect(url_for('login'))

    return render_template('login.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == "POST":
        matricula = request.form['matricula']
        senha = request.form['senha']
        with open ('registros.txt', 'r', encoding='utf-8') as f:
            registros = f.readlines()
            for linha in registros:
                partes = linha.strip().split(',')
                if partes[0].strip() == matricula and partes[3].strip() == senha:
                    flash('Login realizado com sucesso!', 'Success')
                    return redirect(url_for('home'))
        flash('Matrícula ou senha incorretos.', 'Error')
        return redirect(url_for('login'))
    return render_template('login.html')




@app.route('/entrada', methods=['GET', 'POST'])
def entrada():
    if request.method == 'POST':
        mtc = request.form['matricula']
        hr = datetime.now()
        horario = hr.strftime("%d/%m/%Y - %H:%M")
        with open ('folhadeponto.txt', 'a', encoding='utf-8') as f:
            f.write(f'Matrícula: {mtc}, Entrada: {horario}\n')
        return f'Matrícula {mtc} registrada entrada com sucesso às {horario}!'
    return render_template('entrada.html')


@app.route('/saida', methods=['GET', 'POST'])
def saida():
    if request.method == 'POST':
        mt = request.form['matricula']
        time = datetime.now()
        horario_s = time.strftime("%d/%m/%Y - %H:%M")
        with open ('folhadeponto.txt', 'a', encoding='utf-8') as f:
            f.write(f'Matrícula: {mt}, Saída: {horario_s}\n')
        return f'Matrícula {mt} registrada saída com sucesso às {horario_s}!'
    return render_template('saida.html')


@app.route('/consultaponto', methods=['GET', 'POST'])
def consultaponto():
    if request.method == 'POST':
        matricula = request.form['matricula']
        with open('folhadeponto.txt', 'r', encoding='utf-8') as f:
            linhas = f.readlines()
        registros = []
        for linha in linhas:
            if f"Matrícula: {matricula}" in linha:
                # Exemplo de linha: Matrícula: 123, Entrada: 04/10/2025 - 08:00
                partes = linha.strip().split(',')
                tipo = partes[1].split(':')[0].strip()  # Entrada ou Saída
                data_hora = partes[1].split(':')[1].strip()  # 04/10/2025 - 08:00
                data, hora = data_hora.split(' - ')
                registros.append({"data": data, "hora": hora, "tipo": tipo})
        if not registros:
            flash('Matrícula não encontrada.', 'Error')
            return render_template('consultaponto.html', consultado=False)
        return render_template('resultado_consulta.html', registros=registros, consultado=True)
    return render_template('consultaponto.html', consultado=False)



if __name__ == '__main__':
    app.run(debug=True)



