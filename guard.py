import csv

from checks import (
    get_alarm_level,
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
    """Kontrollerar datorerna och skapar säkerhetslarm."""
    alarms = []
    broken = 0

    for row in rows:
        if is_broken(row):
            broken += 1
            continue

        computer = row["Dator"]
        alarm_level = get_alarm_level(row)

        if alarm_level == "KRITISKT":
            alarms.append(
                f"KRITISKT: {computer} - "
                "Outdated and antivirus is off"
            )

        elif alarm_level == "VARNING":
            alarms.append(
                f"VARNING: {computer} - "
                "Security problem detected"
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