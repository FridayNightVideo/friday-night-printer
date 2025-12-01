from flask_cors import CORS
from devfu.flask import DevFUFlask

ROUTE_PREFIX = '/api/'

class FridayNightsPrintService(DevFUFlask):
    def __init__(self, *args, **kwargs):
        DevFUFlask.__init__(self, *args, **kwargs)

app = FridayNightsPrintService(__name__)
app.config.from_pyfile('config.py')

CORS(app)

app.init()
