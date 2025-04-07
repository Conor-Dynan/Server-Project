from markupsafe import escape
from flask import Flask, render_template, send_file




app = Flask(__name__, static_folder='static')

@app.route("/")
def hello_world():
    return render_template('index.html')

@app.route("/video/")
def serveVideo():
    return render_template('video.html')

@app.route("/<path:subpath>/")
def hello(subpath):

    path = f'static/{escape(subpath)}'
    print(path)
    return send_file(path)

