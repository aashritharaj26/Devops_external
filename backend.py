from flask import Flask, request, jsonify

app = Flask(__name__)

# Temporary in-memory database
students = {}

# CREATE - POST
@app.route("/students", methods=["POST"])
def add_student():
    data = request.json
    student_id = str(data.get("id"))  # Convert to string ALWAYS
    
    if data.get("age") < 0:
        return jsonify({"message": "Invalid age"}), 400
    if student_id in students:
        return jsonify({"message": "Student already exists"}), 400

    students[student_id] = {
        "name": data.get("name"),
        "age": data.get("age"),
        "course": data.get("course")
    }
    return jsonify({"message": "Student added", "student": students[student_id]})


# READ - GET all students
@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(students)


# READ - GET single student
@app.route("/students/<id>", methods=["GET"])
def get_student(id):
    id = str(id)  # ensure string
    if id not in students:
        return jsonify({"message": "Student not found"}), 404
    return jsonify(students[id])


# UPDATE - PATCH
@app.route("/students/<id>", methods=["PATCH"])
def update_student(id):
    id = str(id)
    if id not in students:
        return jsonify({"message": "Student not found"}), 404

    data = request.json
    students[id].update(data)
    return jsonify({"message": "Student updated", "student": students[id]})


# DELETE
@app.route("/students/<id>", methods=["DELETE"])
def delete_student(id):
    id = str(id)
    if id not in students:
        return jsonify({"message": "Student not found"}), 404

    del students[id]
    return jsonify({"message": "Student deleted"})


if __name__ == "__main__":
    app.run(debug=False)  # TURN OFF debug reload to keep data persistent
