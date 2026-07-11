from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse
import os

hostName = "localhost"
serverPort = 8080


class MyServer(BaseHTTPRequestHandler):

    def do_GET(self):
        parsed_path = urlparse(self.path)
        path = parsed_path.path

        # Обработка статических файлов (CSS, JS, картинки)
        if path.startswith("/css_files/"):
            self.send_static(path)
            return

        # Обработка HTML страниц
        if path == "/" or path == "/index":
            self.send_html("html_files/home.html")
        elif path == "/contacts":
            self.send_html("html_files/contacts.html")
        elif path == "/products" or path == "/catalog":
            self.send_html("html_files/catalog.html")
        elif path == "/categories":
            self.send_html("html_files/categories.html")
        else:
            self.send_html("html_files/404.html", 404)

    def send_html(self, filename, status_code=200):
        try:
            with open(filename, "r", encoding="utf-8") as file:
                content = file.read()
            self.send_response(status_code)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            self.wfile.write(content.encode("utf-8"))
        except FileNotFoundError:
            self.send_response(404)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            self.wfile.write("<h1>404 - Страница не найдена</h1>".encode("utf-8"))

    def send_static(self, path):
        try:
            file_path = path.lstrip('/')
            if not os.path.exists(file_path):
                self.send_response(404)
                self.end_headers()
                return

            if path.endswith(".css"):
                content_type = "text/css"
            elif path.endswith(".js"):
                content_type = "application/javascript"
            elif path.endswith((".png", ".jpg", ".jpeg", ".gif", ".ico", ".svg", ".webp")):
                content_type = "image/" + path.split(".")[-1]
            else:
                content_type = "application/octet-stream"

            with open(file_path, "rb") as file:
                content = file.read()

            self.send_response(200)
            self.send_header("Content-type", content_type)
            self.end_headers()
            self.wfile.write(content)

        except Exception as e:
            self.send_response(500)
            self.end_headers()
            print(f"Ошибка при отправке статического файла: {e}")

    def do_POST(self):
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length)
        print("Получены данные из формы:", body.decode('utf-8'))

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write("<h1>Спасибо! Форма отправлена.</h1>".encode("utf-8"))


if __name__ == "__main__":
    webServer = HTTPServer((hostName, serverPort), MyServer)
    print(f"Сервер запущен: http://{hostName}:{serverPort}")

    try:
        webServer.serve_forever()
    except KeyboardInterrupt:
        pass

    webServer.server_close()
    print("Сервер остановлен.")