import csv

from checks import (
    is_outdated,
    is_antivirus_off,
    is_broken
)


def load():
    """Läser datorernas information från CSV-filen."""
    with open(
        "computers.csv",
        mode="r",
        encoding="utf-8-sig",
        newline=""
    ) as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    return rows



def check(rows):
    alarms = []
    broken = 0

    for row in rows:
        if is_broken(row):
            broken += 1
            continue

        computer = row["Dator"]

        outdated = is_outdated(row)
        antivirus_off = is_antivirus_off(row)

        if outdated and antivirus_off:
            alarms.append(
                f"KRITISKT: {computer} - "
                "Outdated and antivirus is off"
            )

        elif outdated:
            alarms.append(
                f"VARNING: {computer} - "
                "Not updated in 30 days"
            )

        elif antivirus_off:
            alarms.append(
                f"VARNING: {computer} - "
                "Antivirus is turned off"
            )

    return alarms, broken



try:
    rows = load()
    alarms, broken = check(rows)

    print(f"Computers checked: {len(rows)}")
    print(f"Could not read: {broken}")
    print(f"Security alarms: {len(alarms)}")

    for alarm in alarms:
        print(f"ALARM: {alarm}")

except FileNotFoundError as error:
    print(f"Could not check. Missing file: {error.filename}")

