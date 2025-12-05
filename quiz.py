# Simple Python Quiz App

questions = [
    {
        "question": "What is the capital of India?",
        "options": ["A) Mumbai", "B) Delhi", "C) Kolkata", "D) Chennai"],
        "answer": "B"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["A) Earth", "B) Venus", "C) Mars", "D) Jupiter"],
        "answer": "C"
    },
    {
        "question": "Which data type is used for True/False in Python?",
        "options": ["A) Integer", "B) Boolean", "C) String", "D) Float"],
        "answer": "B"
    }
]

score = 0

print("\n------ QUIZ START ------\n")

for i, q in enumerate(questions, start=1):
    print(f"Q{i}: {q['question']}")
    for option in q['options']:
        print(option)
    
    user_answer = input("Your answer: ").upper()

    if user_answer == q["answer"]:
        print("Correct! ✔️\n")
        score += 1
    else:
        print(f"Wrong ❌ | Correct Answer: {q['answer']}\n")

print("------ QUIZ COMPLETED ------")
print(f"Your Score: {score}/{len(questions)}")

if score == len(questions):
    print("🔥 Excellent!")
elif score >= len(questions)//2:
    print("👍 Good job!")
else:
    print("🙂 Keep practicing!")
