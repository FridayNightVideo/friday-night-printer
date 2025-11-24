from app import app
from services import printer as service
from flask import request, jsonify

@app.route('/api/printer/status')
def get_printer_status():
    return jsonify(service.get_printer_status())

@app.route('/api/printer/print', methods=['POST'])
def print_qr_code():
    # api_key = request.headers.get('X-APIKEY')
    # if api_key != config_key:
    #     return "BAD", 403

    qr_code = request.get_json(force=True)
    return jsonify(service.print_qr_code(qr_code))