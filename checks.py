
from datetime import date


def is_outdated(row, today=None):
    """Kontrollerar om datorn inte uppdaterats på minst 30 dagar."""
    if today is None:
        today = date.today()

    updated = date.fromisoformat(
        row["senast uppdaterad"]
    )

    days = (today - updated).days

    return days >= 30


def is_antivirus_off(row):
    """Kontrollerar om antivirus är avstängt."""
    antivirus = row["antivirus"].strip().lower()

    return antivirus == "nej"

def is_broken(row):
    """Kontrollerar om datorinformationen är ofullständig eller felaktig."""
    if not row.get("Dator"):
        return True

    if not row.get("senast uppdaterad"):
        return True

    if not row.get("antivirus"):
        return True

    try:
        date.fromisoformat(row["senast uppdaterad"])
    except ValueError:
        return True

    if row["antivirus"].strip().lower() not in ["ja", "nej"]:
        return True

    return False
