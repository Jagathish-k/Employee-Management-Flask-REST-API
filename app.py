from flask import Flask, jsonify

app = Flask(__name__)

employees = [
    {"id": 1, "name": "Arun", "department": "IT"},
    {"id": 2, "name": "Priya", "department": "HR"},
    {"id": 3, "name": "Karthick", "department": "IT"},
    {"id": 4, "name": "Sneha", "department": "MECH"}
]

# 1. Home API
@app.route('/')
def home():
    return jsonify({
        "message": "Welcome to the Employee Management API"
    })

# 2. Get all employees
@app.route('/employees', methods=['GET'])
def get_employees():
    return jsonify(employees)

# 3. Get employee by ID
@app.route('/employees/<int:id>', methods=['GET'])
def get_employee(id):
    for emp in employees:
        if emp['id'] == id:
            return jsonify(emp)

    return jsonify({"message": "Employee not found"}), 404

# 4. Get employee count
@app.route('/employees/count', methods=['GET'])
def employees_count():
    return jsonify({
        "total_employees": len(employees)
    })

# 5. Get employees by department
@app.route('/department/<dept>', methods=['GET'])
def get_department(dept):
    result = []

    for emp in employees:
        if emp['department'].lower() == dept.lower():
            result.append(emp)

    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)

