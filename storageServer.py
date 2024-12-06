from http.server import BaseHTTPRequestHandler, HTTPServer

HOST = "localhost"
PORT = 9000


class myHTTPServer(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/":
            self.path = '/index.html'

        try:
            file_to_open = open(self.path[1:]).read()
            self.send_response(200, 'nice')
            self.send_header("Content-type", "text/html")
            self.end_headers()
            self.wfile.write(bytes(file_to_open, 'utf-8'))
        except:
            self.send_response(404, 'fuck')
            self.send_header("Content-type", "text/html")
            self.end_headers()
            self.wfile.write(b'404-not fount')

    
#jinja seems to be the best course of action for setting thus up

server = HTTPServer((HOST,PORT), myHTTPServer)
print("server now running")
server.serve_forever()
server.server_close()
print("server down")
