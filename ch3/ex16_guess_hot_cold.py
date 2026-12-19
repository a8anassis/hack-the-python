"""Μάντεψε τον μυστικό αριθμό. Ζέστη ή κρύο."""

# Δήλωση και αρχικοποίηση μεταβλητών
SECRET = 42
attempts = 0
previous_distance = 0

# Είσοδος δεδομένων και επεξεργασία δεδομένων
while True:
    guess = int(input("Μάντεψε τον μυστικό αριθμό: "))
    attempts += 1

    if guess != SECRET:
        distance = abs(guess - SECRET)

        if attempts == 1:
            print("Λάθος! Δοκιμάστε ξανά.")
        elif distance < previous_distance:
            print("Ζέστη! Πλησιάζετε.")
        else:
            print("Κρύο! Απομακρύνεστε.")

        previous_distance = distance
        continue

    print(f"Σωστά! Μαντέψατε τον μυστικό αριθμό σε {attempts} προσπάθειες.")
    break