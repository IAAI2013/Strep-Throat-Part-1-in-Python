def find_prob(a, b):
    if a == 1:
        prob_a = 0.2
        if b == 1:
            prob_bga = 0.85
        elif b == 2:
            prob_bga = 0.15
        else:
            print("Invalid Choice")

        prob_ab = prob_a * prob_bga
        print("Probability of b given a:", prob_bga)
        print("Probability of both events occuring:", prob_ab)

    elif a == 2:
        prob_a = 0.8
        if b == 1:
            prob_bga = 0.02
        elif b == 2:
            prob_bga = 0.98
        else:
            print("Invalid Choice")
        prob_ab = prob_a * prob_bga
        print("Probability of b and a:", prob_bga)
        print("Probability of both events occuringL", prob_ab)

    else:
        print("Invalid Choice")

print("Calculating the probabilities. Please enter the choice for the events...")

print("Person having strep throat? \n 1. Yes \n 2. No")
a = int(input("Enter your choice (1/2): "))

print("Person having tested positive? \n 1. Yes \n 2. No")
b = int(input("Enter your choice (1/2): "))

print("Probabilties for event a and b:")
find_prob(a, b)