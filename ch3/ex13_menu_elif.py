"""Ένα μενού επιλογών ποτ επαναλαμβάνεται μέχρι να επιλέξει ο χρήστης έξοδο."""

while True:
    print("1. One player game")
    print("2. Two player game")
    print("3. Team game")
    print("4. Exit")

    choice = int(input("Επιλέξτε μία από τις παραπάνω επιλογές: "))

    if choice == 4:
        print("Έξοδος από το πρόγραμμα...")
        break

    if choice == 1:
        print("Ένα παιχνίδι για έναν παίκτη.")
    elif choice == 2:
        print("Ένα παιχνίδι για δύο παίκτες.")
    elif choice == 3:
        print("Ένα παιχνίδι για ομάδες.")
    else:
        print("Μη έγκυρη επιλογή. Δοκιμάστε ξανά.")

print("Τέλος προγράμματος. Σας ευχαριστούμε που παίξατε!")
