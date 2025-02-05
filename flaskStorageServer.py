from markupsafe import escape
from os import listdir
from flask import Flask 


app = Flask(__name__)

@app.route("/")
def hello_world():
    directories = listdir(r"/home/cptndumbass")
    return f'{directories}'

@app.route("/<path:subpath>/")
def hello(subpath):

    path = f'/home/cptndumbass/{escape(subpath)}'
    directories = listdir(path)
    return f'{directories}'


# TODO have the URL routes correspond to file system routes. This will work by starting with the home directory 
#and appending url paths to it.