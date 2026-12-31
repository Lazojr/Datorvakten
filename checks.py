from datetime import date


def is_outdated(row, today=None):
    """Kontrollerar om datorn inte har uppdaterats på minst 30 dagar."""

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


def get_errors(row):
    """Identifierar felaktig eller saknad datorinformation."""

    errors = []

    computer = row.get("Dator", "").strip()
    updated = row.get("senast uppdaterad", "").strip()
    antivirus = row.get("antivirus", "").strip()

    if not computer:
        errors.append("Computer name is missing")

    if not updated:
        errors.append("Update date is missing")
    else:
        try:
            date.fromisoformat(updated)
        except ValueError:
            errors.append(f"Invalid date format ({updated})")

    if not antivirus:
        errors.append("Antivirus information is missing")
    elif antivirus.lower() not in ["ja", "nej"]:
        errors.append(f"Invalid antivirus value ({antivirus})")

    return errors


def is_broken(row):
    """Kontrollerar om datorns information är felaktig."""

    return len(get_errors(row)) > 0


def get_alarm_level(row):
    """Bestämmer datorns säkerhetsnivå."""

    outdated = is_outdated(row)
    antivirus_off = is_antivirus_off(row)

    if outdated and antivirus_off:
        return "KRITISKT"

    elif outdated or antivirus_off:
        return "VARNING"

    return None