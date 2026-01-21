import random

subjects = [
    "Salman Khan",
    "Cristiano Ronaldo",
    "Arvind Kejriwal",
    "A Group of Monkets"
]

actions = [
    "eats",
    "launches",
    "throws",
    "declares"
]
places = [
    "Bollywood Party",
    "India gate",
    "Jungle",
    "during IPL"
]
while True:
    subject = random.choice(subjects)
    actions = random.choice(actions)
    places = random.choice(places)

    headline = f"Breaking News: {subject} {actions} at {places}"
    print("\n" + headline)

    user_input = input("\nDo you want another headline? (yes/no): ").strip().lower()
    if user_input != 'yes':
        break

    print("\nThanks for using the Fake Headline Generator!")
