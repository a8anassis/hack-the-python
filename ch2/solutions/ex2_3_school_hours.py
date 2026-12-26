"""Διαβάζει πόσες ώρες την ημέρα είναι ο χρήστης στο σχολείο
και εκτυπώνει πόσες ώρες και πόσες ολόκληρες μέρες περνάει
στο σχολείο σε μία σχολική χρονιά.
"""

WEEKS_PER_SCHOOL_YEAR = 36
SCHOOL_DAYS_PER_WEEK = 5
HOURS_PER_DAY = 24

# Εισαγωγή δεδομένων από τον χρήστη
hours_per_school_day = int(input("Πόσες ώρες την ημέρα είσαι στο σχολείο; "))

# Επεξεργασία δεδομένων
total_hours = hours_per_school_day * SCHOOL_DAYS_PER_WEEK * WEEKS_PER_SCHOOL_YEAR
whole_days = total_hours // HOURS_PER_DAY

# Εκτύπωση αποτελεσμάτων
print(f"Ώρες στο σχολείο τη σχολική χρονιά = {total_hours}")
print(f"Δηλαδή περίπου {whole_days} ολόκληρες μέρες!")
