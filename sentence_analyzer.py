
# Sentence Analysis Using Function and Dictionary

def analyze_sentence(sentence):

    words = sentence.lower().split()

    # Count total words
    total_words = len(words)

    # Find longest word
    longest_word = max(words, key=len)

    # Count word frequency
    word_count = {}

    for word in words:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1

    # Display results
    print("\n----- Sentence Analysis -----")
    print("Total Words:", total_words)
    print("Longest Word:", longest_word)

    print("Word Frequency:")
    for word, count in word_count.items():
        print(word, ":", count)

sentence = input("Enter a sentence: ")

if sentence.strip():
    analyze_sentence(sentence)
else:
    print("Please enter a valid sentence.")
