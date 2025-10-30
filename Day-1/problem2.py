import time

quiz_data = [

        {"question": "What is the output of '2 ** 3' in Python?", "options": ["A) 8", "B) 6", "C) 9", "D) Error"], "answer": "A"},
        {"question": "Which data type is immutable in Python?", "options": ["A) List", "B) Tuple", "C) Dictionary", "D) Set"], "answer": "B"},
        {"question": "What keyword is used to define a function in Python?", "options": ["A) loop", "B) define", "C) def", "D) function"], "answer": "C"},
        {"question": "Which loop executes at least once before checking the condition?", "options": ["A) for loop", "B) while loop", "C) if-else", "D) do-while loop"], "answer": "D"},
        {"question": "What is the correct way to access a dictionary value?", "options": ["A) dict[key]", "B) dict.value", "C) dict->key", "D) dict.get"], "answer": "A"}
    ]

def display_quiz(quiz_data):
    print("welcome to this bakwas game")
    score = 0
    for quiz_qstn in quiz_data:
        print(quiz_qstn["question"])
        for quiz_optn in quiz_qstn["options"]:
            print(quiz_optn)
            
        timeout = time.time() + 10  # 10 seconds from now
        answered = False
        
        while time.time() < timeout and not answered:
            remaining = int(timeout - time.time())
            print(f"\rTime remaining: {remaining} seconds", end="")
            
            opt = input("\nEnter your choice (A/B/C/D): ").upper()
            if opt:
                answered = True
                if opt == quiz_qstn["answer"]:
                    print("7 croreeeeeeee")
                    score += 10
                else:
                    print(f"No, the correct answer is: {quiz_qstn['answer']}")
                    score -= 5
                    
        if not answered:
            print("\nTime's up! Moving to next question")
            score -= 5
            
    print(f"\nYour final score is: {score}")
display_quiz(quiz_data)

    
