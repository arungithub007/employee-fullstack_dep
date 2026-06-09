from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
import pymysql

pymysql.install_as_MySQLdb()
app = Flask(__name__)
CORS(app)

app.config['SQLALCHEMY_DATABASE_URI'] = (
    'mysql+pymysql://admin:Xd2mf1t4YhLkhdXSCzlZ@database-1.cr2i8o6uod9u.ap-south-1.rds.amazonaws.com/officedb'
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class Employee(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    department = db.Column(db.String(100))
    email = db.Column(db.String(100))

@app.route('/')
def home():
    return "Backend Running Successfully"

@app.route('/employees', methods=['GET'])
def get_employees():
    employees = Employee.query.all()
    return jsonify([{
        'id': emp.id,
        'name': emp.name,
        'department': emp.department,
        'email': emp.email
    } for emp in employees])

@app.route('/employees', methods=['POST'])
def add_employee():
    data = request.get_json()
    emp = Employee(name=data['name'], department=data['department'], email=data['email'])
    db.session.add(emp)
    db.session.commit()
    return jsonify({'message': 'Employee Added'})

@app.route('/employees/<int:id>', methods=['PUT'])
def update_employee(id):
    emp = Employee.query.get(id)
    if not emp:
        return jsonify({'message': 'Employee Not Found'}), 404
    data = request.get_json()
    emp.name, emp.department, emp.email = data['name'], data['department'], data['email']
    db.session.commit()
    return jsonify({'message': 'Employee Updated'})

@app.route('/employees/<int:id>', methods=['DELETE'])
def delete_employee(id):
    emp = Employee.query.get(id)
    if not emp:
        return jsonify({'message': 'Employee Not Found'}), 404
    db.session.delete(emp)
    db.session.commit()
    return jsonify({'message': 'Employee Deleted'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

