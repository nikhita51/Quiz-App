import requests
import random
import html
while True:
    print("====================================")
    print("            QUIZ APP")
    print("====================================")

    print("1. Start Quiz")
    print("2. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        url = "https://opentdb.com/api.php?amount=10&type=multiple"
        response = requests.get(url)
        data = response.json()

        questions = data["results"]
        score = 0
        question = questions[0]

        for question in questions :
            print("category:", question["category"])
            print("difficulty:",question["difficulty"])
            print()
            print(html.unescape(question["question"]))
            print()

            options = question["incorrect_answers"]
            options.append(question["correct_answer"])

            
            random.shuffle(options)

            print()

            for i in range(len(options)):
                print(i+1, ".", html.unescape(options[i]))

            answer = int(input("enter your answer:"))
            selected_answer = options[ answer - 1 ]

            if selected_answer == question["correct_answer"]:
                print("correct!")
                score += 1
            else:
                print("wrong!")
                print("correct answer:",html.unescape(question["correct_answer"]))

            print("-------------------------------------")  

        print()
        print("Quiz Finished!")
        print("Your Score:", score, "/", len(questions)) 

    elif choice == "2":
        print("Thank you for playing!")
        break

    else:
        print("Invalid choice")