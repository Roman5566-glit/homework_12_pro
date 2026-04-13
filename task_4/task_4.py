import http.server
import socketserver
import threading
from typing import Tuple


class ThreadedHTTPServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
    """This class allows the server to process each request in a separate thread"""
    daemon_threads = True


class MyHandler(http.server.SimpleHTTPRequestHandler):
    """A class for processing incoming HTTP requests"""

    def do_GET(self) -> None:
        """GET request processing"""
        self.send_response(200)
        self.send_header("Content-type", "text/plain; charset=utf-8")
        self.end_headers()

        thread_name = threading.current_thread().name
        message = f"Привет! Ваш запрос обработан в потоке: {thread_name}\n"

        self.wfile.write(message.encode("utf-8"))


def run_server(port: int = 8000) -> None:
    server_address: Tuple[str, int] = ("", port)

    with ThreadedHTTPServer(server_address, MyHandler) as httpd:
        print(f"Сервер запущен на порту {port}...")
        print("Используйте Ctrl+C для остановки.")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nСервер остановлен.")


if __name__ == "__main__":
    run_server()
