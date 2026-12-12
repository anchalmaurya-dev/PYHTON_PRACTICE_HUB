def quiz_game():
    print("\n===== PYTHON QUIZ GAME =====")

    questions = [
        {
            "question": "Which language are we using?",
            "options": ["1. Java", "2. Python", "3. C++", "4. HTML"],
            "answer": "2"
        },
        {
            "question": "Which keyword is used to define a function?",
            "options": ["1. function", "2. define", "3. def", "4. fun"],
            "answer": "3"
        },
        {
            "question": "Which data type is immutable?",
            "options": ["1. List", "2. Dictionary", "3. Set", "4. Tuple"],
            "answer": "4"
        },
        {
            "question": "Which loop runs while a condition is true?",
            "options": ["1. for", "2. while", "3. if", "4. break"],
            "answer": "2"
        }
    ]

    score = 0

    for item in questions:
        print("\n" + item["question"])

        for option in item["options"]:
            print(option)

        user_answer = input("Enter your answer (1-4): ")

        if user_answer == item["answer"]:
            print("Correct answer!")
            score += 1
        else:
            print("Wrong answer!")
            
    print("\n===== QUIZ RESULT =====")
    print("Your score:", score, "/", len(questions))


if __name__ == "__main__":
    quiz_game()