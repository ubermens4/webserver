import http.server
import socketserver
import os

PORT = 8080
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def log_message(self, format, *args):
        print(f"[{self.address_string()}] {format % args}")

if __name__ == "__main__":
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"✅ Сервер запущен на порту {PORT}")
        print(f"📁 Папка: {DIRECTORY}")
        print(f"🌐 Открой: http://flowpay.mooo.com")
        print("Нажми Ctrl+C чтобы остановить")
        httpd.serve_forever()
