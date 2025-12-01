from app import app
from services import printer as service
from flask import request, jsonify

# route to get the status of the printer
@app.route('/api/printer/status')
def get_printer_status():
    return jsonify(service.get_printer_status())

# route to print the qr-code
@app.route('/api/printer/print', methods=['POST'])
def print_qr_code():
    qr_code = request.get_json(force=True) # get the base64 string qr-code image from request
    return jsonify(service.print_qr_code(qr_code)) # print qr-code and return the base64 string qr-code image