"""Διαβάζει πόσα τραγούδια έχει η playlist του χρήστη
και εκτυπώνει τη συνολική διάρκεια σε λεπτά, καθώς και σε ώρες και λεπτά.
"""

MINUTES_PER_SONG = 3
MINUTES_PER_HOUR = 60

# Εισαγωγή δεδομένων από τον χρήστη
songs = int(input("Πόσα τραγούδια έχει η playlist σου; "))

# Επεξεργασία δεδομένων
total_minutes = songs * MINUTES_PER_SONG
hours = total_minutes // MINUTES_PER_HOUR
minutes = total_minutes % MINUTES_PER_HOUR

# Εκτύπωση αποτελεσμάτων
print(f"Διάρκεια playlist = {total_minutes} λεπτά")
print(f"Δηλαδή {hours} ώρες και {minutes} λεπτά!")
