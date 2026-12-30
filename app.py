from wsgiref.simple_server import make_server
import redis

db = redis.Redis(host="redis")

def app(environ, start_response):
    if environ["PATH_INFO"] != "/":
        start_response("404 Not Found", [("Content-Type", "text/plain")])
        return [b"Not found"]
    visits = db.incr("visits")
    start_response("200 OK", [("Content-Type", "text/html; charset=utf-8")])
    return [f'<body style="background: lightblue; margin: 0; height: 100vh; display: grid; place-items: center; text-align: center"><div>Hello!<br>Visits: {visits}</div></body>'.encode()]

if __name__ == "__main__":
    make_server("", 8000, app).serve_forever()