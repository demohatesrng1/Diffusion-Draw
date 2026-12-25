import os
import webbrowser

import uvicorn

from Backend.server import app

# Open the drawing page and start the server
webbrowser.open("file://" + os.path.abspath("frontend/index.html"))
uvicorn.run(app, port=8000)
