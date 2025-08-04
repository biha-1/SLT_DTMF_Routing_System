from collections import Counter

def predict_category(answers):
    if not answers:
        return "General Support"
    
    # Only count categories where answer was "1" (Yes)
    positive_categories = [
        ans['category'] for ans in answers if ans['response'] == '1'
    ]
    
    if not positive_categories:
        return "General Support"
        
    return Counter(positive_categories).most_common(1)[0][0]