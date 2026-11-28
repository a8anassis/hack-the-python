"""Ο χρήστης πόσα λεπτά την ημέρα παίζει video games και το πρόγραμμα επιστρέφει πόσες ώρες και
πόσα λεπτά παίζει σε ένα χρόνο, όπου 1 έτος = 365 ημέρες."""

DAYS_IN_YEAR = 365
MINUTES_IN_HOUR = 60

# Είσοδος δεδομένων από τον χρήστη
daily_minutes = int(input("Πόσα λεπτά την ημέρα παίζετε video games; "))

# Επεξεργασία δεδομένων
yearly_minutes = daily_minutes * DAYS_IN_YEAR
yearly_hours = yearly_minutes // MINUTES_IN_HOUR
remaining_minutes = yearly_minutes % MINUTES_IN_HOUR

# Εκτύπωση αποτελεσμάτων
print(f"Παίζετε {yearly_hours} ώρες και {remaining_minutes} λεπτά το χρόνο video games.")