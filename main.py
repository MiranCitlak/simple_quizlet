score = 0

questions = [
    {
        "question": "What is the capital of France?",
        "answers": ["A. London", "B. Paris", "C. Berlin", "D. Madrid"],
        "correct": "B"
    },
    {
        "question": "What language are we learning?",
        "answers": ["A. Java", "B. C#", "C. Python", "D. C++"],
        "correct": "C"
    },
    {
        "question": "What is 5 + 3?",
        "answers": ["A. 6", "B. 7", "C. 8", "D. 9"],
        "correct": "C"
    }
]

for question in questions:
    print("\n" + question["question"])
    for answer in question["answers"]:
        print(answer)
    user_answer = input("Enter your answer: ")
    if user_answer.upper() == question["correct"]:
        print("Correct!")
        score += 1
    else:
        print("Wrong!")
print("\nQuiz finished!")
print("Your score:", score, "/", len(questions))