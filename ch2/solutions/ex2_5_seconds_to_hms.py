"""Διαβάζει έναν αριθμό δευτερολέπτων και εκτυπώνει
πόσες ώρες, λεπτά και δευτερόλεπτα αντιστοιχούν.
"""

SECONDS_PER_HOUR = 3600
SECONDS_PER_MINUTE = 60

# Εισαγωγή δεδομένων από τον χρήστη
total_seconds = int(input("Εισάγετε τον αριθμό των δευτερολέπτων: "))

# Επεξεργασία δεδομένων
hours = total_seconds // SECONDS_PER_HOUR
remaining_seconds = total_seconds % SECONDS_PER_HOUR
minutes = remaining_seconds // SECONDS_PER_MINUTE
seconds = remaining_seconds % SECONDS_PER_MINUTE

# Εκτύπωση αποτελεσμάτων
print(f"{hours} ώρες, {minutes} λεπτά και {seconds} δευτερόλεπτα")
