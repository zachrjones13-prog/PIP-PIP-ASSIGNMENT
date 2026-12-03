import requests
import random
import html



def get_questions():
    """get five questions from the api."""
    try:
        url = "https://opentdb.com/api.php?amount=5&type=multiple"
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        if data["response_code"] == 0:
            return data["results"]
        elif data["response_code"] == 5:
            print("too many requests. please wait 5 seconds.")
        else:
            print("there was a problem getting questions.")

        return []

    except requests.exceptions.RequestException:
        print("unable to connect to the trivia api.")
        return []


def prepare_answers(question):
    """get the answers and mix them up."""
    answers = question["incorrect_answers"]
    answers.append(question["correct_answer"])

    answers = [html.unescape(answer) for answer in answers]

    random.shuffle(answers)

    return answers


def display_question(question, answers, number):
    """show the question and answers."""
    print(f"\nquestion {number} of 5")
    print(f"category: {html.unescape(question['category'])}")
    print(f"difficulty: {question['difficulty']}")
    print(html.unescape(question["question"]))

    for number, answer in enumerate(answers, 1):
        print(f"{number}. {answer}")

def get_user_answer():
    """get the player's answer."""
    answer = input("\nenter your answer (1-4): ")

    while answer not in ["1", "2", "3", "4"]:
        print("invalid answer. enter a number from 1 to 4.")
        answer = input("enter your answer (1-4): ")

    return int(answer)


def ask_question(question, number, score):
    """ask a question and check the answer."""
    answers = prepare_answers(question)

    display_question(question, answers, number)

    answer = get_user_answer()

    if answers[answer - 1] == html.unescape(question["correct_answer"]):
        print("correct!")
        score += 1
    else:
        print("incorrect!")
        print(f"the correct answer was: {html.unescape(question['correct_answer'])}")

    print(f"current score: {score}/{number}")

    return score

def display_results(score, total):
    """show the final score."""
    incorrect = total - score
    percentage = (score / total) * 100

    print("\n========================================")
    print("              final results")
    print("========================================")
    print(f"total questions:    {total}")
    print(f"correct answers:    {score}")
    print(f"incorrect answers:  {incorrect}")
    print(f"percentage score:   {percentage:.1f}%")
    print("\nthank you for playing!")

def main():
    """start the trivia game."""
    print("Welcome to Trivia")

    print("========================================")
    print("            trivia challenge")
    print("========================================")

    print("getting questions...")

    questions = get_questions()

    if len(questions) == 0:
        print("program ended.")
        return

    print(f"{len(questions)} questions ready!")

    score = 0

    for number, question in enumerate(questions, 1):
        score = ask_question(question, number, score)

    display_results(score, len(questions))


if __name__ == "__main__":
    main()
