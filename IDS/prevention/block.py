import subprocess

WHITELIST_FILE = "config/whitelist.txt"
blocked_ips = set()

def load_whitelist():
    try:
        with open(WHITELIST_FILE) as f:
            return {line.strip() for line in f}
    except FileNotFoundError:
        return set()

blocked_ips = set()

def block_ip(ip, alert):
    whitelist = load_whitelist()

    if ip in whitelist:
        print(f"[IPS] IP {ip} est dans la whitelist, pas de blocage.")
        return

    if ip in blocked_ips:
        print(f"[IPS] IP {ip} déjà bloquée, passage.")
        return

def is_blocked(ip):
    return ip in blocked_ips

    # Lancer Ansible et vérifier succès
    result = subprocess.run([
        "ansible-playbook",
        "-i", "ansible/inventory",
        "ansible/block_ip.yml",
        "--extra-vars", f"target_ip={ip}"
    ], capture_output=True, text=True)

    if result.returncode == 0:
        blocked_ips.add(ip)
        print(f"[IPS] IP bloquée: {ip}")
    else:
        print(f"[ERREUR IPS] Impossible de bloquer {ip}:\n{result.stdout}\n{result.stderr}")

