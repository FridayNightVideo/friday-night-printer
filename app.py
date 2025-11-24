from flask_cors import CORS
from devfu.flask import DevFUFlask
from auth import FridayNightsPrintServiceAuth
from services import user

ROUTE_PREFIX = '/api/'

class FridayNightsPrintService(DevFUFlask):
    def __init__(self, *args, **kwargs):
        DevFUFlask.__init__(self, *args, **kwargs)

app = FridayNightsPrintService(__name__)
app.config.from_pyfile('config.py')

# auth = FridayNightsPrintServiceAuth(app, user)

CORS(app)

app.init()
