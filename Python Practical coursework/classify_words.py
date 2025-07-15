import re

def classify_word(word):
    classification = {}
    word_stripped = word.strip()
    
    # Check starting character
    if not word_stripped:
        classification['start'] = 'empty'
    elif word_stripped[0].isdigit():
        classification['start'] = 'digit'
    elif word_stripped[0].lower() in 'aeiou':
        classification['start'] = 'vowel'
    elif word_stripped[0].isalpha():
        classification['start'] = 'consonant'
    else:
        classification['start'] = 'special character'

    # Check content type
    if word_stripped.isalpha():
        classification['content'] = 'alphabetic'
    elif word_stripped.isdigit():
        classification['content'] = 'digit'
    elif re.fullmatch(r'[^\w\s]+', word_stripped):
        classification['content'] = 'special characters'
    else:
        classification['content'] = 'mixed'

    # Palindrome check (ignore case and spaces)
    cleaned = re.sub(r'[^a-zA-Z0-9]', '', word_stripped).lower()
    classification['palindrome'] = cleaned == cleaned[::-1] and cleaned != ''

    # Mathematical symbols check
    math_symbols = set('+-*/=%')
    classification['math_symbols'] = any(char in math_symbols for char in word_stripped)

    return classification


def main():
    user_input = input("Enter a list of words or phrases separated by commas: ")
    words = [w.strip() for w in user_input.split(',') if w.strip()]
    print("\nClassification Results:\n")
    for word in words:
        result = classify_word(word)
        print(f"Word/Phrase: '{word}'")
        print(f"  Starts with: {result['start']}")
        print(f"  Content type: {result['content']}")
        print(f"  Is palindrome: {'Yes' if result['palindrome'] else 'No'}")
        print(f"  Contains math symbols: {'Yes' if result['math_symbols'] else 'No'}")
        print()

if __name__ == "__main__":
    main() 