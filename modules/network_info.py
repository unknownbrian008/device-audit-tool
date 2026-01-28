import psutil

def get_network_info():
    interfaces = {}

    for iface, addrs in psutil.net_if_addrs().items():
        interfaces[iface] = []

        for addr in addrs:
            interfaces[iface].append({
                "family": str(addr.family),
                "address": addr.address,
                "netmask": addr.netmask
            })

    return interfaces
