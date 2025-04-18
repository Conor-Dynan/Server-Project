import os
from markupsafe import escape
from flask import Flask, abort, render_template, send_file, request, url_for




app = Flask(__name__, static_folder='static')

app.config["UPLOAD_FOLDER"] = "static/"

@app.route("/")
def hello_world():
    return render_template('index.html')


#These could be the same method, but I reckon its easier to read this way.
@app.route("/", methods = ['POST'])
def upload():
    f = request.files['file']
    if f.filename != '':
        f.save(app.config["UPLOAD_FOLDER"] + f.filename)
    return render_template('index.html')

@app.route("/video/<fileRoute>")
def serveVideo(fileRoute):
    
    return render_template('video.html', file = fileRoute)

@app.route("/media/", defaults={'dirPath':'static'})#ill fix later
@app.route("/media/<path:dirPath>")
def dir_list(dirPath):
    
    if not os.path.exists(dirPath):
        return abort(404)
    elif '.mp4' in dirPath:
        #this needs its own method
        params = dirPath.split('/')
        file = params[-1]
        return render_template('video.html', file=file)
    elif '.' in dirPath:
        #same
        return send_file(dirPath)
    
    files =  os.listdir(dirPath)
    return render_template('media.html', files=files)