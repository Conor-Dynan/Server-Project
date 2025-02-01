from os import listdir
from os.path import isfile, join
from http.server import BaseHTTPRequestHandler, HTTPServer
from jinja2 import Environment, FileSystemLoader

HOST = "localhost"
PORT = 9000


class myHTTPServer(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/":
            self.path = '/index.html'

        try:
            env = Environment(loader=FileSystemLoader('.'))
            template = env.get_template(self.path[1:])
            message = "iudfhisdfh"
            self.send_response(200, 'nice')
            self.send_header("Content-type", "text/html")
            self.end_headers()
            self.wfile.write(bytes(template.render(message = message), 'utf-8'))
        except:
            self.send_response(404, 'fuck')
            self.send_header("Content-type", "text/html")
            self.end_headers()
            self.wfile.write(b'404-not fount')

    

print(listdir(".."))
server = HTTPServer((HOST,PORT), myHTTPServer)
print("server now running")
server.serve_forever()
server.server_close()
print("server down")
