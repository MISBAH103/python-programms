def quiz_game():
    # Welcome Message
    print("Welcome to the Quiz Game!")
    print("Answer the following questions by typing A, B, C, or D.\n")
    
    # Initialize score
    score = 0

    # Question 1
    print("Question 1: What is the capital of France?")
    print("A. Berlin")
    print("B. Madrid")
    print("C. Paris")
    print("D. Rome")
    answer = input("Your answer: ").strip().upper()
    if answer == "C":
        print("Correct!\n")
        score += 1
    else:
        print("Wrong! The correct answer was C. Paris.\n")

    # Question 2
    print("Question 2: Which planet is known as the Red Planet?")
    print("A. Earth")
    print("B. Mars")
    print("C. Jupiter")
    print("D. Venus")
    answer = input("Your answer: ").strip().upper()
    if answer == "B":
        print("Correct!\n")
        score += 1
    else:
        print("Wrong! The correct answer was B. Mars.\n")

    # Question 3
    print("Question 3: Who wrote 'Romeo and Juliet'?")
    print("A. Charles Dickens")
    print("B. J.K. Rowling")
    print("C. William Shakespeare")
    print("D. Mark Twain")
    answer = input("Your answer: ").strip().upper()
    if answer == "C":
        print("Correct!\n")
        score += 1
    else:
        print("Wrong! The correct answer was C. William Shakespeare.\n")

    # Final Score
    print(f"Quiz Over! Your final score is {score}/3.")
    if score == 3:
        print("Excellent! You're a genius!")
    elif score == 2:
        print("Good job! Almost there!")
    elif score == 1:
        print("You got some right! Keep learning!")
    else:
        print("Better luck next time!")

# Run the quiz game
quiz_game()
