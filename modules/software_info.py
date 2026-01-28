import platform
import subprocess

def get_software_info():
    os_type = platform.system()

    software = []

    try:
        if os_type == "Linux":
            output = subprocess.check_output(["dpkg", "-l"], text=True)
            software = output.splitlines()

        elif os_type == "Darwin":
            output = subprocess.check_output(["brew", "list"], text=True)
            software = output.splitlines()

        elif os_type == "Windows":
            output = subprocess.check_output(
                ["wmic", "product", "get", "name"],
                text=True,
                shell=True
            )
            software = output.splitlines()

    except Exception as e:
        software.append(f"Error collecting software: {e}")

    return software
