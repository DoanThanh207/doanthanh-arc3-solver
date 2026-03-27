from arc_agi import Arcade
from arc_agi.server import create_app
from waitress import serve
import os

def start_server(port=8001):
    # Use absolute path for reliability in various execution contexts
    environments_dir = os.path.join(os.path.dirname(__file__), "environment_files")
    arcade = Arcade(operation_mode="offline", environments_dir=environments_dir)
    app, api = create_app(arcade)
    
    print(f"Starting ARC-AGI server on port {port} (Waitress WSGI)")
    serve(app, host="127.0.0.1", port=port)

if __name__ == "__main__":
    start_server()
