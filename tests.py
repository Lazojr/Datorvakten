from checks import (
    is_outdated,
    is_antivirus_off,
    is_broken
)

from datetime import date

today = date(2026, 12, 31)


# TEST DATA

# Normal computer
normal = {
    "Dator": "PC-001",
    "senast uppdaterad": "2026-12-20",
    "antivirus": "Ja"
}

# Outdated computer
old = {
    "Dator": "PC-002",
    "senast uppdaterad": "2026-11-30",
    "antivirus": "Ja"
}

# Antivirus turned off
no_antivirus = {
    "Dator": "PC-003",
    "senast uppdaterad": "2026-12-20",
    "antivirus": "Nej"
}

# Missing information
broken = {
    "Dator": "PC-004",
    "senast uppdaterad": "",
    "antivirus": "Ja"
}

# Critical computer
critical = {
    "Dator": "PC-005",
    "senast uppdaterad": "2026-10-01",
    "antivirus": "Nej"
}

# Antivirus with spaces and lowercase
no_antivirus_spaces = {
    "Dator": "PC-006",
    "senast uppdaterad": "2026-12-20",
    "antivirus": " Nej "
}

# Missing computer name
missing_name = {
    "Dator": "",
    "senast uppdaterad": "2026-12-20",
    "antivirus": "Ja"
}

# Invalid date
invalid_date = {
    "Dator": "PC-007",
    "senast uppdaterad": "2026-99-99",
    "antivirus": "Ja"
}


# TEST 1: Normal computer
assert is_outdated(normal, today) == False
assert is_antivirus_off(normal) == False
assert is_broken(normal) == False

# TEST 2: Outdated computer
assert is_outdated(old, today) == True
assert is_antivirus_off(old) == False
assert is_broken(old) == False

# TEST 3: Antivirus turned off
assert is_outdated(no_antivirus, today) == False
assert is_antivirus_off(no_antivirus) == True
assert is_broken(no_antivirus) == False

# TEST 4: Missing information
assert is_broken(broken) == True

# TEST 5: Critical computer
assert is_outdated(critical, today) == True
assert is_antivirus_off(critical) == True
assert is_broken(critical) == False

# TEST 6: Antivirus with spaces and lowercase
assert is_antivirus_off(no_antivirus_spaces) == True

# TEST 7: Missing computer name
assert is_broken(missing_name) == True

# TEST 8: Invalid date
assert is_broken(invalid_date) == True


print("All tests passed!")
print("8 test groups completed successfully.")