from collections import Counter


def feedback(guess, answer):
    result = ["b"] * 5
    remaining = Counter()
    for i in range(5):
        if guess[i] == answer[i]:
            result[i] = "g"
        else:
            remaining[answer[i]] += 1
    for i in range(5):
        if result[i] == "b" and remaining[guess[i]] > 0:
            result[i] = "y"
            remaining[guess[i]] -= 1
    return "".join(result)


def filter_words(words, guess, pattern):
    return [w for w in words if feedback(guess, w) == pattern]


def best_guess(words):
    freq = Counter(c for w in words for c in set(w))
    return max(words, key=lambda w: sum(freq[c] for c in set(w)))


def main():
    words = open("words.txt").read().split()
    guess = "crane"
    while True:
        print("Guess:", guess)
        pattern = input("Feedback (g/y/b): ").strip()
        if pattern == "ggggg":
            print("Solved!")
            break
        words = filter_words(words, guess, pattern)
        if not words:
            print("No words left. Check your feedback.")
            break
        guess = best_guess(words)


from collections import Counter


def feedback(guess, answer):
    result = ["b"] * 5
    remaining = list(answer)

    for i in range(5):
        if guess[i] == answer[i]:
            result[i] = "g"
            remaining[i] = None

    for i in range(5):
        if result[i] == "b" and guess[i] in remaining:
            result[i] = "y"
            remaining[remaining.index(guess[i])] = None

    return "".join(result)


def filter_words(words, guess, pattern):
    return [w for w in words if feedback(guess, w) == pattern]


def best_guess(words):
    counts = Counter("".join(words))

    def score(word):
        return sum(counts[c] for c in set(word))

    return max(words, key=score)


def main():
    words = open("words.txt").read().split()
    guess = "crane"

    while True:
        print("Guess:", guess)
        pattern = input("Feedback (g/y/b): ").strip().lower()

        if pattern == "ggggg":
            print("Solved!")
            break

        words = filter_words(words, guess, pattern)
        if not words:
            print("No words left. Check your feedback.")
            break

        guess = best_guess(words)


main()
