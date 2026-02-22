
import random

subjects = [
    "Shahrukh Khan",
    "Virat Kohli",
    "Nirmala Sitharaman",
    "A Mumbai cat",
    "A group of Monkeys",
    "Prime Minister Modi",
    "Auto Rickshaw Driver from Delhi"
]

actions = [
    "launches",
    "cancels",
    "dances with",
    "eats",
    "declares war on",
    "orders",
    "celebrates"
]

places_or_things = [
    "at Red Fort",
    "in Mumbai Local Train",
    "a plate of samosa",
    "at Ganga Ghat",
    "during IPL Match",
    "at India Gate"
]

while True:
    chosen_subject = random.choice(subjects)
    chosen_action = random.choice(actions)
    chosen_place_or_thing = random.choice(places_or_things)

    headline = f"BREAKING NEWS: {chosen_subject} {chosen_action} {chosen_place_or_thing}"
    print("\n" + headline)

    user_input = input("\nDo you want another headline? (YES/NO): ").strip().lower()
    if user_input == "no":
        break

print("\nThanks for using the Fake News Headline Generator. Have a fun day!")
