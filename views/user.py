# from devfu.flask.json import json_data
# from flask import jsonify, request
#
# from app import app, auth
# from services import user as service
#
#
# @app.route('/api/user')
# @auth.secure()
# def get_all_user():
#     return jsonify(service.get_all_users())
#
#
# @app.route('/api/user/<int:user_id>')
# @auth.secure()
# def get_user_by_id(user_id: int):
#     u = service.get_user(user_id)
#     if not u:
#         return "404 Not Found", 404
#
#     return jsonify(u)
#
#
# @app.route('/api/user', methods=['POST'])
# @auth.secure()
# @json_data(required_fields=['name', 'email', 'role', 'enabled'])
# def create_user():
#     data = request.get_json(force=True)
#     new_id = service.insert_user(data)
#     return jsonify(service.get_user(new_id))
#
#
# @app.route('/api/user/<int:user_id>', methods=['PUT'])
# @auth.secure()
# @json_data(required_fields=['name', 'email', 'role', 'enabled'])
# def update_user(user_id: int):
#     u = service.get_user(user_id)
#     if not u:
#         return "404 Not Found", 404
#
#     data = request.get_json(force=True)
#     data['id'] = user_id
#     service.update_user(data)
#     return jsonify(service.get_user(user_id))
#
#
# @app.route('/api/user/<int:user_id>', methods=['DELETE'])
# @auth.secure()
# def delete_user(user_id: int):
#     u = service.get_user(user_id)
#     if not u:
#         return "404 Not Found", 404
#
#     service.delete_user(user_id)
#     return jsonify({"status": "OK"})
#
#
# @app.route('/api/user/<int:user_id>', methods=['PATCH'])
# @auth.secure()
# def patch_user(user_id: int):
#     u = service.get_user(user_id)
#     data = request.get_json(force=True)
#     if not u:
#         return "404 Not Found", 404
#
#     try:
#         service.patch_user(user_id, data)
#     except ValueError as e:
#         return jsonify({"status": "ERROR", "message": str(e)}), 400
#
#     return jsonify({"status": "OK"}), 200
