from flask import Blueprint, render_template, request, redirect, url_for
from bson.objectid import ObjectId
from . import mongo

bp = Blueprint('main', __name__)

@bp.route('/', methods=['GET', 'POST'])
def index():
    tasks_collection = mongo.db.tasks
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        if title:
            tasks_collection.insert_one({"title": title, "completed": False})
        return redirect(url_for('main.index'))

    tasks = list(tasks_collection.find().sort("_id", -1))
    return render_template('index.html', tasks=tasks)

@bp.route('/edit/<id>', methods=['GET', 'POST'])
def edit(id):
    tasks_collection = mongo.db.tasks
    task = tasks_collection.find_one({"_id": ObjectId(id)})

    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        if title:
            tasks_collection.update_one({"_id": ObjectId(id)}, {"$set": {"title": title}})
            return redirect(url_for('main.index'))
    return render_template('edit.html', task=task)

@bp.route('/toggle/<id>', methods=['POST'])
def toggle(id):
    tasks_collection = mongo.db.tasks
    task = tasks_collection.find_one({"_id": ObjectId(id)})
    tasks_collection.update_one(
        {"_id": ObjectId(id)},
        {"$set": {"completed": not task["completed"]}}
    )
    return redirect(url_for('main.index'))

@bp.route('/delete/<id>', methods=['POST'])
def delete(id):
    tasks_collection = mongo.db.tasks
    tasks_collection.delete_one({"_id": ObjectId(id)})
    return redirect(url_for('main.index'))
