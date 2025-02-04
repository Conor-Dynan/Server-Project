from markupsafe import escape
from os import listdir
from flask import Flask 


app = Flask(__name__)

@app.route("/")
def hello_world():
    directories = listdir("Home")
    return f'{directories}'

@app.route("/find/<subpath>/")
def hello(subpath):

    directories = listdir(escape(subpath))
    return f'{directories}'


# TODO have the URL routes correspond to file system routes. This will work by stariting with the home directory 
#and appending url paths to it.