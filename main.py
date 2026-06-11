import random

flashcards = {}

def add_flashcard():
    question = input("Enter the question: ")
    answer = input("Enter the answer: ")
    flashcards[question] = answer
    print("Flashcard added successfully!")

def view_flashcards():
    if not flashcards:
        print("No flashcards available.")
        return
    print("Flashcards:")
    for question, answer in flashcards.items():
        print(f"Question: {question}")
        print(f"Answer: {answer}\n")

def quiz():
    if not flashcards:
        print("No flashcards available for quiz.")
        return
    
    score = 0

    questions = list(flashcards.keys())
    random.shuffle(questions)

    print("\nQuiz Started")

    for question in questions:
        user_answer = input(f"{question}:")

        if user_answer.lower() == flashcards[question].lower():
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! The correct answer is: {flashcards[question]}\n")

    print("Quiz Completed!")
    print(f"Your Score: {score}/{len(questions)}\n")

def main():
    while True:
        print("Flashcards Learning App")
        print("1. Add Flashcard")
        print("2. View Flashcards")
        print("3. Start Quiz")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            add_flashcard()
        elif choice == '2':
            view_flashcards()
        elif choice == '3':
            quiz()
        elif choice == '4':
            print("Thank you for using the app!")
            break
        else:
            print("Invalid choice. Please try again.")

main()