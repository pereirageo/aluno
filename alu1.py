from flask import Flask, render_template, request,url_for
app = Flask(__name__)
aluno = [
{ 'nome': 'Fernando',
 'idade': '15',
 'status': 'Aprovado',
 'nota':'8'
 },
 { 'nome': 'Mariana',
 'idade': '16',
 'status': 'Aprovado',
 'nota':'9'
 },
 { 'nome': 'Vitória',
 'idade': '16',
 'status': 'Aprovado',
 'nota':'8'
 }

]

@app.route('/')
def principal():
    return render_template('index.html',aluno=aluno)



@app.route('/adicionar', methods=['POST'])
def adicionar():
    nome= request.form['nome']
    idade= request.form['idade']
    nota= request.form['nota']
    status= request.form['status']

    aluno.append(("nome":nome,"idade":idade,":status":status,"nota":nota))
    return redirect(url_for('index'))


app.run()
