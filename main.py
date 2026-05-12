# Storing 10 quotes as a list of tuples (quote, author)
quotes_list = [
    ("The only way to do great work is to love what you do.", "Steve Jobs"),
    ("Life is what happens when you're busy making other plans.", "John Lennon"),
    ("The future belongs to those who believe in the beauty of their dreams.", "Eleanor Roosevelt"),
    ("It does not matter how slowly you go as long as you do not stop.", "Confucius"),
    ("Success is not final, failure is not fatal: it is the courage to continue that counts.", "Winston Churchill"),
    ("In the middle of every difficulty lies opportunity.", "Albert Einstein"),
    ("The only limit to our realization of tomorrow will be our doubts of today.", "Franklin D. Roosevelt"),
    ("Do what you can, with what you have, where you are.", "Theodore Roosevelt"),
    ("Be yourself; everyone else is already taken.", "Oscar Wilde"),
    ("Happiness is not something readymade. It comes from your own actions.", "Dalai Lama")
]

# Optional: Display the quotes
if __name__ == "__main__":
    print(f"--- Loaded {len(quotes_list)} Quotes ---\n")
    for i, (quote, author) in enumerate(quotes_list, 1):
        print(f"{i}. \"{quote}\" - {author}")

# display a random quote each time the program runs using import_random
import random
def display_random_quote(quotes):
    quote, author = random.choice(quotes)
    print(f"\nRandom Quote:\n\"{quote}\" - {author}")
if __name__ == "__main__":
    display_random_quote(quotes_list)

    