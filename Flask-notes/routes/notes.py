from flask import Blueprint, request, jsonify
from models.note import Note

notes_bp = Blueprint("notes", __name__)

# Fake database
notes = [
    Note(1, "First Note", "This is your first note!"),
    Note(2, "Second Note", "This is your second note!")
]

@notes_bp.route("/notes", methods=["GET"])
def get_notes():
    return jsonify([note.to_dict() for note in notes])

@notes_bp.route("/notes/<int:note_id>", methods=["GET"])
def get_note(note_id):
    for note in notes:
        if note.id == note_id:
            return jsonify(note.to_dict())
    return jsonify({"error": "Note not found"}), 404

@notes_bp.route("/notes", methods=["POST"])
def add_note():
    data = request.json
    new_id = len(notes) + 1
    note = Note(new_id, data["title"], data["content"])
    notes.append(note)
    return jsonify(note.to_dict()), 201

@notes_bp.route("/notes/<int:note_id>", methods=["PUT"])
def update_note(note_id):
    data = request.json
    for note in notes:
        if note.id == note_id:
            note.title = data.get("title", note.title)
            note.content = data.get("content", note.content)
            return jsonify(note.to_dict())
    return jsonify({"error": "Note not found"}), 404

@notes_bp.route("/notes/<int:note_id>", methods=["DELETE"])
def delete_note(note_id):
    global notes
    notes = [note for note in notes if note.id != note_id]
    return jsonify({"message": f"Note {note_id} deleted"})
