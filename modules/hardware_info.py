import psutil

def get_hardware_info():
    cpu = {
        "cores": psutil.cpu_count(logical=False),
        "threads": psutil.cpu_count(logical=True),
        "usage_percent": psutil.cpu_percent(interval=1)
    }

    memory = psutil.virtual_memory()._asdict()
    disk = [d._asdict() for d in psutil.disk_partitions()]

    return {
        "cpu": cpu,
        "memory": memory,
        "disks": disk
    }
