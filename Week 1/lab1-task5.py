import string


def get_unique_words(sentence):
    """Processes a sentence and returns a sorted list of unique lowercase words."""
    # Convert to lowercase so 'Python' and 'python' are treated as the same word
    cleaned = sentence.lower()
    
    # Remove all punctuation characters using str.translate()
    cleaned = cleaned.translate(str.maketrans("", "", string.punctuation))
    
    # Split into a list of words, convert to a set for uniqueness, then sort alphabetically
    unique_words = sorted(set(cleaned.split()))
    return unique_words


def main():
    sentence = input("Enter a sentence: ").strip()

    # Handle empty input gracefully
    if not sentence:
        print("No input provided. Please enter a non-empty sentence.")
        return

    words = get_unique_words(sentence)

    if not words:
        print("No valid words found (input contained only punctuation).")
    else:
        print("\nUnique words in alphabetical order:")
        for word in words:
            print(f"- {word}")


if __name__ == "__main__":
    main()
