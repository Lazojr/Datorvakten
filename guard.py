import csv

from checks import (
    get_alarm_level,
    get_errors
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
    errors_found = []

    for row in rows:
        errors = get_errors(row)

        if errors:
            computer = row.get("Dator", "").strip()
            computer = computer or "Unknown computer"

            for error in errors:
                errors_found.append(
                    f"{computer}: {error}"
                )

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

    return alarms, errors_found


try:
    rows = load()
    alarms, errors_found = check(rows)

    broken_computers = len({
        error.split(": ", 1)[0]
        for error in errors_found
    })

    print(f"Computers checked: {len(rows)}")
    print(f"Could not read: {broken_computers}")
    print(f"Security alarms: {len(alarms)}")

    if errors_found:
        print("\nDATA ERRORS:")

        for error in errors_found:
            print(f"ERROR: {error}")

    if alarms:
        print("\nSECURITY ALARMS:")

        for alarm in alarms:
            print(f"ALARM: {alarm}")

except FileNotFoundError as error:
    print(f"Could not check. Missing file: {error.filename}")