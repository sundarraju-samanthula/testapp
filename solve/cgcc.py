import subprocess
import tempfile
import os

import subprocess
import tempfile
import os

import os
import subprocess
from django.conf import settings

def run_c_code(code):
    # 1. Define the sandbox folder
    sandbox_dir = settings.DOCKER_SANDBOX

    # 2. Ensure it exists
    os.makedirs(sandbox_dir, exist_ok=True)

    # 3. Write the program to program.c
    program_path = os.path.join(sandbox_dir, "program.c")
    with open(program_path, "w") as f:
        f.write(code)

    # 4. Build your docker command
    docker_cmd = [
        "docker", "run", "--rm",
        "-v", f"{sandbox_dir}:/runner:rw",
        "--cpus=0.5",
        "--memory=128m",
        "safe-c-runner",
        "bash", "-c", "cd /runner && gcc program.c -o program.out 2>&1 && timeout 2s ./program.out"
    ]

    # 5. Execute inside docker
    try:
        result = subprocess.check_output(docker_cmd, stderr=subprocess.STDOUT, text=True)
    except subprocess.CalledProcessError as e:
        result = e.output

    return result
