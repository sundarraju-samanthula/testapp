import tempfile
import subprocess
import os
from django.conf import settings

def run_python_code(user_code):
    # Save user code to temp file
    with tempfile.NamedTemporaryFile(delete=False, suffix=".py") as tmp:
        tmp.write(user_code.encode())
        temp_path = tmp.name

    # Run inside docker
    docker_cmd = [
        "docker", "run", "--rm",

        # Memory limit: 128 MB
        "--memory=128m",

        # Max 50% of a CPU core
        "--cpus=0.5",

        # Disable network
        "--network", "none",

        "-v", f"{temp_path}:/sandbox/program.py:ro",
        "safe-python-runner"
    ]

    try:
        result = subprocess.run(docker_cmd, capture_output=True, text=True, timeout=5)
        return result.stdout + result.stderr
    except Exception as e:
        return str(e)
