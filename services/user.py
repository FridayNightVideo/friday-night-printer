# from typing import List
# from devfu.flask import auth
# from devfu.db import Database
# from tzlocal import get_localzone
#
# # FUDU TEMPLATE FILE
# # If you edit this file, consider if your changes need to be pushed
#
# def set_user_defaults(user):
#     if not user.get('tz', False):
#         user['tz'] = get_localzone().key
#
#     user_defaults = {
#         'role': 'VIEWER',
#         'enabled': False,
#     }
#
#     for k, v in user_defaults.items():
#         if not user.get(k):
#             user[k] = v
#
#     return user
#
# def get_all_users() -> List[dict]:
#     sql = """
#         SELECT
#             u.id,
#             u.`name`,
#             u.email,
#             u.role,
#             u.remote_system_identity,
#             u.enabled,
#             u.tz
#
#         FROM `user` AS u
#         """
#
#     with Database() as db:
#         return db.query_list(sql)
#
# def get_user(user_id: int, include_password: bool = False) -> dict:
#     sql = """
#         SELECT
#             u.id,
#             u.`name`,
#             u.email,
#             u.password,
#             u.role,
#             u.remote_system_identity,
#             u.enabled,
#             u.tz
#
#         FROM `user` AS u
#         WHERE id=:user_id
#         """
#
#     with Database() as db:
#         user = db.query_one(sql, user_id=user_id)
#         if user and not include_password:
#             user.pop('password')
#
#         return user
#
# def get_user_by_remote(remote: str) -> dict:
#     sql = """
#         SELECT
#             u.id,
#             u.`name`,
#             u.email,
#             u.role,
#             u.remote_system_identity,
#             u.enabled,
#             u.password,
#             u.tz
#
#         FROM `user` AS u
#         WHERE LOWER(remote_system_identity)=LOWER(:remote)
#         """
#
#     with Database() as db:
#         return db.query_one(sql, remote=remote)
#
# def find_user(email: str) -> dict:
#     """
#     Used by authentication to find a user by a email address. It's necessary to return the salted password as part of
#     the return value due to this.
#
#     :param email: The email address
#     :return: dict
#     """
#     sql = """
#         SELECT
#             u.id,
#             u.`name`,
#             u.email,
#             u.role,
#             u.remote_system_identity,
#             u.enabled,
#             u.password,
#             u.tz
#
#         FROM `user` AS u
#         WHERE LOWER(email)=LOWER(:email)
#         """
#
#     with Database() as db:
#         return db.query_one(sql, email=email)
#
# def update_user(user: dict):
#     """
#     Update the specified user in the database with the given information. The password will be hashed. If you do not
#     want to update the password do not pass it in or pass in None
#     """
#     for nullable in ['password', 'remote_system_identity']:
#         user[nullable] = user[nullable] if nullable in user and user[nullable] else None
#
#     if 'password' in user and user['password']:
#         user['password'] = auth.generate_password_hash(user['password'])
#
#     user = set_user_defaults(user)
#
#     sql = """
#         UPDATE `user`
#         SET
#             `name`=:name,
#             email=:email,
#             `password`=COALESCE(:password, `password`),
#             `role`=:role,
#             enabled=:enabled,
#             tz=:tz
#
#         WHERE id=:id
#     """
#
#     with Database() as db:
#         db.execute(sql, **user)
#
# def update_password(user_id: int, new_password: str) -> bool:
#     hashed_password = auth.generate_password_hash(new_password)
#
#     sql = "UPDATE `user` SET `password`=:password WHERE id=:user_id"
#
#     with Database() as db:
#         db.execute(sql, user_id=user_id, password=hashed_password)
#         return True
#
# def insert_user(user: dict) -> int:
#     """
#     Insert a new user, hashing the password if it's set.
#     """
#
#     if 'email' not in user:
#         return 0
#
#     if find_user(user['email']):
#         return 0
#
#     for nullable in ['password', 'remote_system_identity']:
#         user[nullable] = user[nullable] if nullable in user and \
#                                            (user[nullable] or not nullable.endswith('_id')) else None
#
#     if 'password' in user and user['password']:
#         user['password'] = auth.generate_password_hash(user['password'])
#
#     if not 'enabled' in user:
#         user['enabled'] = True
#
#     user = set_user_defaults(user)
#
#
#     sql = """
#         INSERT INTO `user`(`name`,email,`password`,`role`, `remote_system_identity`, enabled,tz)
#         VALUES (:name,:email,:password,:role,:remote_system_identity,:enabled,:tz)
#     """
#
#     with Database() as db:
#         db.execute(sql, **user)
#         return db.last_id()
#
# def delete_user(user_id: int):
#     sql = """
#         DELETE FROM user
#         WHERE id=:user_id
#     """
#
#     with Database() as db:
#         db.execute(sql, user_id=user_id)
#
# def patch_user(user_id: int, data: dict):
#     """
#
#     :param user_id:
#     :param data:
#     """
#     patchable_fields = ["name", "email", "remote_system_identity", "role", "enabled", "tz"]
#
#     for k in data.keys():
#         if k not in patchable_fields:
#             raise ValueError("Invalid field '{}'".format(k))
#
#     used = ["`{0}`=:{0}".format(f) for f in data.keys()]
#
#     sql = "UPDATE `user` SET {} WHERE id=:user_id".format(",".join(used))
#     print(sql)
#
#     with Database() as db:
#         db.execute(sql, user_id=user_id, **data)
