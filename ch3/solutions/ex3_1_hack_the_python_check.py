"""Διαβάζει την ηλικία του χρήστη και εκτυπώνει True αν είναι από 12 έως 17 ετών
(ηλικία Hack The Python), αλλιώς False.
"""

# Δήλωση και αρχικοποίηση σταθερών
MIN_AGE = 12
MAX_AGE = 17

# Είσοδος δεδομένων
age = int(input("Ηλικία: "))

# Επεξεργασία δεδομένων
is_hack_the_python_age = MIN_AGE <= age <= MAX_AGE

# Εκτύπωση αποτελέσματος
print(f"Ηλικία για Hack The Python; {is_hack_the_python_age}")
