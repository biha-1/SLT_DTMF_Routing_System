import json
from dtmf_handler import get_dtmf_input

def load_questions():
    """Load questions from JSON file"""
    try:
        with open('data/question_bank.json', 'r') as f:
            return {q['id']: q for q in json.load(f)}
    except FileNotFoundError:
        print("Error: Question bank file not found")
        return {}
    except json.JSONDecodeError:
        print("Error: Invalid JSON in question bank")
        return {}

def run_questionnaire():
    """Run the DTMF questionnaire flow"""
    questions = load_questions()
    if not questions:
        return None

    current_id = 1
    answers = []
    question_count = 0

    while current_id and question_count < 5:
        q = questions.get(current_id)
        if not q:
            break

        print(f"\n{q['question']}")
        print("1: Yes")
        print("2: No")

        choice = get_dtmf_input()
        if choice not in q['follow_up']:
            print("Invalid input. Please try again.")
            continue

        answers.append({
            'question_id': current_id,
            'response': choice,
            'category': q['category']
        })

        current_id = q['follow_up'][choice]
        question_count += 1

    return answers