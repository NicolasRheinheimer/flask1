from flask import Blueprint, render_template, request, redirect, url_for
from app.models import db, Tarefa

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    """Página principal que exibe todas as tarefas e formulário de adição"""
    tarefas = Tarefa.query.all()
    return render_template('index.html', tarefas=tarefas)

@main_bp.route('/adicionar', methods=['POST'])
def adicionar_tarefa():
    """Processa o formulário de adição de tarefa"""
    descricao = request.form.get('descricao', '').strip()
    
    if descricao:
        nova_tarefa = Tarefa(descricao=descricao)
        db.session.add(nova_tarefa)
        db.session.commit()
    
    return redirect(url_for('main.index'))

@main_bp.route('/excluir/<int:tarefa_id>')
def excluir_tarefa(tarefa_id):
    """Exclui uma tarefa pelo ID"""
    tarefa = Tarefa.query.get_or_404(tarefa_id)
    db.session.delete(tarefa)
    db.session.commit()
    return redirect(url_for('main.index'))

@main_bp.route('/editar/<int:tarefa_id>', methods=['GET', 'POST'])
def editar_tarefa(tarefa_id):
    """Edita uma tarefa pelo ID"""
    tarefa = Tarefa.query.get_or_404(tarefa_id)
    
    if request.method == 'POST':
        nova_descricao = request.form.get('descricao', '').strip()
        if nova_descricao:
            tarefa.descricao = nova_descricao
            db.session.commit()
        return redirect(url_for('main.index'))
    
    return render_template('editar.html', tarefa=tarefa)
