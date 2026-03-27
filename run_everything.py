import threading
import time
import os
import requests
import subprocess
import sys
from server import start_server

def run_server():
    try:
        start_server(port=8001)
    except Exception as e:
        print(f"Server error: {e}")

if __name__ == "__main__":
    # Start server in a daemon thread
    server_thread = threading.Thread(target=run_server, daemon=True)
    server_thread.start()
    
    # Wait for server to be ready
    print("Waiting for local ARC-AGI server to start...")
    max_retries = 10
    for i in range(max_retries):
        try:
            r = requests.get("http://127.0.0.1:8001/api/games", timeout=2)
            if r.status_code == 200:
                print("Server is ready!")
                break
        except:
            pass
        time.sleep(1)
    else:
        print("Server failed to start!")
        sys.exit(1)

    # Run the agent using subprocess
    print("\n" + "="*50)
    print("RUNNING AGENT: BfsAgent ON simple_game-v1")
    print("="*50 + "\n")
    
    base_dir = os.path.dirname(os.path.abspath(__file__))
    cmd = [
        os.path.join(base_dir, "venv", "Scripts", "python.exe"),
        "-u",
        os.path.join(base_dir, "ARC-AGI-3-Agents", "main.py"),
        "--agent=bfsagent",
        "--game=simple_game-v1"
    ]
    
    # Set environment variables for the subprocess to use local server
    env = os.environ.copy()
    env["HOST"] = "127.0.0.1"
    env["PORT"] = "8001"
    env["SCHEME"] = "http"
    env["ARC_API_KEY"] = "local"
    env["OPERATION_MODE"] = "ONLINE"
    
    process = subprocess.Popen(cmd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, cwd=base_dir)
    
    # Print output in real-time
    for line in process.stdout:
        print(line, end="")
        
    process.wait()
    print("\n" + "="*50)
    print(f"Agent finished with exit code {process.returncode}")
    print("="*50)
