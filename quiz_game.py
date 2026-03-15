def quiz_game():
    score = 0
    total_questions = 5

    print("===== PYTHON QUIZ GAME =====")

    answer = input("1. What does CPU stand for? ")
    if answer.lower() == "central processing unit":
        print("Correct!\n")
        score += 1
    else:
        print("Wrong! Correct answer: Central Processing Unit\n")

    answer = input("2. Which language is widely used for AI and Data Science? ")
    if answer.lower() == "python":
        print("Correct!\n")
        score += 1
    else:
        print("Wrong! Correct answer: Python\n")

    answer = input("3. What does RAM stand for? ")
    if answer.lower() == "random access memory":
        print("Correct!\n")
        score += 1
    else:
        print("Wrong! Correct answer: Random Access Memory\n")

    answer = input("4. What does HTML stand for? ")
    if answer.lower() == "hypertext markup language":
        print("Correct!\n")
        score += 1
    else:
        print("Wrong! Correct answer: HyperText Markup Language\n")

    answer = input("5. What does SQL stand for? ")
    if answer.lower() == "structured query language":
        print("Correct!\n")
        score += 1
    else:
        print("Wrong! Correct answer: Structured Query Language\n")

    percentage = (score / total_questions) * 100

    print("===== QUIZ RESULT =====")
    print("Your Score:", score, "/", total_questions)
    print("Percentage:", percentage, "%")


while True:
    quiz_game()

    play_again = input("Do you want to play again? (yes/no): ")

    if play_again.lower() != "yes":
        print("Thank you for playing!")
        break
