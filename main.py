# Main entry point for UWSGI or if you want to run it without using Tornado
from app import app
from config import HOST, PORT
# noinspection PyUnresolvedReferences
from views import *


if __name__ == '__main__':
    print("Starting FridayNightsPrintService in from", __file__)
    app.run(debug=True, host=HOST, port=PORT)