from flask import Blueprint, render_template, request, redirect, url_for, jsonify
from models import db, Task

# A Blueprint is a way to group related routes in their own file,
# then "plug them in" to the main app later.
main = Blueprint('main', __name__)


@main.route('/')
def index():
    tasks = Task.query.order_by(Task.created_at.desc()).all()
    return render_template('index.html', tasks=tasks)


@main.route('/add', methods=['POST'])
def add_task():
    title = request.form.get('title', '').strip()
    if title:
        task = Task(title=title)
        db.session.add(task)
        db.session.commit()
    return redirect(url_for('main.index'))


@main.route('/edit/<int:task_id>', methods=['POST'])
def edit_task(task_id):
    task = Task.query.get_or_404(task_id)
    new_title = request.form.get('title', '').strip()
    if new_title:
        task.title = new_title
        db.session.commit()
    return redirect(url_for('main.index'))


@main.route('/toggle/<int:task_id>', methods=['POST'])
def toggle_task(task_id):
    task = Task.query.get_or_404(task_id)
    task.completed = not task.completed
    db.session.commit()
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return jsonify({'id': task.id, 'completed': task.completed})
    return redirect(url_for('main.index'))


@main.route('/delete/<int:task_id>', methods=['POST'])
def delete_task(task_id):
    task = Task.query.get_or_404(task_id)
    db.session.delete(task)
    db.session.commit()
    return redirect(url_for('main.index'))