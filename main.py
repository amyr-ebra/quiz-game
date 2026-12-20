questions = [
    {
        "question": "Who is the best football player?",
        "options" : ["A) Messi", "B) Ronaldo", "C) Neymar", "D) Mbappe"],
        "answer"  : "B"
    },
    {
        "question": "What is the best car in the world?",
        "options" : ["A) Benz", "B) Porsche", "C) BMW", "D) Bugatti"],
        "answer"  : "D"
    },
    {
        "question": "What is the most popular country in the world?",
        "options" : ["A) Iran", "B) United States", "C) United Kingdom", "D) Germany"],
        "answer"  : "B"
    }
]

for question in questions:
    print(question["question"])
    for option in question["options"]:
        print(option)

    valid_choices = [
        option.split(")", 1)[0].strip().upper()
        for option in question["options"]
    ]

    while True:
        user_answer = input("Please enter one of " + ", ".join(valid_choices) + ": ").strip().upper()
        if user_answer in valid_choices:
            break
        print("Invalid choice. Please choose " + ", ".join(valid_choices) + ".")

    if user_answer.upper() == question["answer"]:
        print("Yoohoo!")
    else:
        print("Oops!")
