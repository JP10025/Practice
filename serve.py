#!/usr/bin/env python3
"""
Simple development server to serve the repository over HTTP.

Usage:
    python3 serve.py [PORT]

Defaults to port 8000 (or the `PORT` environment variable).
"""
import os
import sys
import http.server
import socketserver
import argparse
import webbrowser


def main():
    parser = argparse.ArgumentParser(description="Serve the current directory over HTTP for quick browser testing")
    parser.add_argument("port", nargs="?", type=int, default=int(os.environ.get("PORT", 8000)))
    args = parser.parse_args()
    port = args.port

    handler = http.server.SimpleHTTPRequestHandler
    with socketserver.TCPServer(("0.0.0.0", port), handler) as httpd:
        url = f"http://127.0.0.1:{port}/"
        print(f"Serving {os.getcwd()} at {url}")
        try:
            webbrowser.open(url)
        except Exception:
            pass
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print('\nShutting down server')


if __name__ == "__main__":
    main()
