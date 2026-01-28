import psutil
import os

def get_security_info():
    users = [u._asdict() for u in psutil.users()]
    processes = []

    for p in psutil.process_iter(['pid', 'name', 'username']):
        processes.append(p.info)

    return {
        "users": users,
        "running_processes": processes,
        "is_admin": os.geteuid() == 0 if hasattr(os, "geteuid") else "unknown"
    }
