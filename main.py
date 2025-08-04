from question_flow import run_questionnaire
from classifier import predict_category

def main():
    print("Welcome to Sri Lanka Telecom.")
    answers = run_questionnaire()

    if not answers:
        print("Unable to gather enough input. Routing to general support.")
        return

    final_category = predict_category(answers)
    print(f"\nRouting call to: {final_category} support team.")

if __name__ == "__main__":
    main()