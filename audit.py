import json
from datetime import datetime
from modules.system_info import get_system_info
from modules.hardware_info import get_hardware_info
from modules.network_info import get_network_info
from modules.security_info import get_security_info
from modules.software_info import get_software_info

def run_audit():
    audit_data = {
        "timestamp": datetime.utcnow().isoformat(),
        "system": get_system_info(),
        "hardware": get_hardware_info(),
        "network": get_network_info(),
        "security": get_security_info(),
        "software": get_software_info()
    }

    filename = f"reports/audit_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

    with open(filename, "w") as f:
        json.dump(audit_data, f, indent=4)

    print(f"[+] Audit complete: {filename}")

if __name__ == "__main__":
    run_audit()
