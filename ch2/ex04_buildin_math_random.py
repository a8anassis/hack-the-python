"""Χρησιμοποιεί συναρτήσει της Python και την κλάση math για να εκτελέσει μαθηματικούς υπολογισμούς."""

import math
import random

num1, num2, num3 = 10, -5, 12

min_value = min(num1, num2, num3)  # επιστρέφει τον μικρότερο αριθμό
max_value = max(num1, num2, num3)  # επιστρέφει τον μεγαλύτερο αριθμό
abs_value = abs(num2)               # επιστρέφει την απόλυτη τιμή του αριθμού
sum_value = sum([num1, num2, num3])      # επιστρέφει το άθροισμα των αριθμών


# Math library - Math module
sqrt_value = math.sqrt(num1)        # επιστρέφει την τετραγωνική ρίζα του αριθμού


# random library - Random module
random_value = random.randint(1, 6) # επιστρέφει έναν τυχαίο ακέραιο αριθμό μεταξύ 1 και 6 (συμπεριλαμβανομένων)


# Εκτύπωση αποτελεσμάτων
print("Ο μικρότερος αριθμός είναι:", min_value)
print("Ο μεγαλύτερος αριθμός είναι:", max_value)
print("Η απόλυτη τιμή του αριθμού είναι:", abs_value)
print("Το άθροισμα των αριθμών είναι:", sum_value)
print("Η τετραγωνική ρίζα του αριθμού είναι:", sqrt_value)
print("Ένας τυχαίος αριθμός μεταξύ 1 και 6 είναι:", random_value)