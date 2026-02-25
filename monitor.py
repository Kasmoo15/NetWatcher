import subprocess

def ping(ip):
    try:
        result = subprocess.run(
            ["ping", "-n", "1", "-w", "1000", ip],
            capture_output=True,
            text=True
        )

        output = result.stdout.lower()

        # vrai succès uniquement si TTL présent
        if "ttl=" in output:
            return True
        else:
            return False

    except Exception:
        return False