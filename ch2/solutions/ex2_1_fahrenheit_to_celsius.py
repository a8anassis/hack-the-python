"""Διαβάζει μια θερμοκρασία σε βαθμούς Fahrenheit (ακέραιο)
και εκτυπώνει την αντίστοιχη θερμοκρασία σε βαθμούς Celsius (ακέραιο).
"""

FAHRENHEIT_OFFSET = 32

# Εισαγωγή δεδομένων από τον χρήστη
fahrenheit = int(input("Εισάγετε τη θερμοκρασία σε βαθμούς Fahrenheit: "))

# Επεξεργασία δεδομένων
celsius = (fahrenheit - FAHRENHEIT_OFFSET) * 5 // 9

# Εκτύπωση αποτελεσμάτων
print(f"{fahrenheit} βαθμοί Fahrenheit = {celsius} βαθμοί Celsius")
