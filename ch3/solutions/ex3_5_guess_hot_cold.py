"""Μάντεψε τον αριθμό: Ζέστη ή Κρύο."""

# Δήλωση και αρχικοποίηση μεταβλητών
SECRET = 42
attempts = 0
previous_distance = 0

while True:
    # Είσοδος δεδομένων
    guess = int(input("Μάντεψε (1-100): "))
    attempts += 1

    if guess != SECRET:
        distance = abs(guess - SECRET)
        if attempts == 1:
            print("Λάθος, ξαναπροσπάθησε!")
        elif distance < previous_distance:
            print("Ζέστη!")
        else:
            print("Κρύο!")
        previous_distance = distance
        continue

    print(f"Bingo! Τον βρήκες σε {attempts} προσπάθειες.")
    break
