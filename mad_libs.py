from random import choice
import re

stories = [
    "1. The World's Worst Wedding\n"
    "Yesterday, <person1> married a <adjective1> <animal1>. "
    "The bride arrived riding a <noun1>, while the groom was busy <verb_ending_in_ing1>. "
    "The priest screamed '<exclamation1>!' and ran away. "
    "It was the happiest disaster in history.",

    "2. My Evil Pet\n"
    "I adopted a <adjective1> <animal1> named <name1>. "
    "Every morning, it steals my <noun1> and hides inside the refrigerator. "
    "Yesterday, it demanded <food1> for breakfast. "
    "I think my pet is secretly planning to become the president.",

    "3. The Billionaire Idiot\n"
    "<person1> suddenly became a billionaire and immediately bought a golden <noun1>. "
    "They hired a <adjective1> <animal1> as their personal assistant. "
    "Their first business idea was to sell <plural_noun1> to aliens. "
    "Unfortunately, they went bankrupt after <number1> days.",

    "4. The Restaurant From Hell\n"
    "Welcome to <restaurant_name1>, the world's most <adjective1> restaurant. "
    "Our chef prepares <food1> using a dirty <noun1>. "
    "The waiter is a <animal1> who communicates by <verb_ending_in_ing1>. "
    "We guarantee that you will never want to eat here again.",

    "5. The Alien Tourist\n"
    "An alien named <name1> landed in my backyard. "
    "It had <number1> eyes and a very <adjective1> nose. "
    "It asked me for directions to the nearest <noun1>. "
    "Before leaving, it ate my <food1> and declared Earth delicious.",

    "6. The Gym Disaster\n"
    "My fitness trainer, <person1>, told me to lift a <noun1>. "
    "After doing <number1> push-ups, I started <verb_ending_in_ing1>. "
    "A <adjective1> <animal1> laughed at me from the treadmill. "
    "I decided that sleeping was a better workout.",

    "7. The President's New Law\n"
    "President <person1> announced that everyone must wear a <noun1> on their head. "
    "Anyone who refuses must pay <number1> dollars. "
    "The citizens became extremely <adjective1> and started <verb_ending_in_ing1> in the streets. "
    "The president declared it a national celebration.",

    "8. My First Day as a Teacher\n"
    "On my first day at school, I saw a <adjective1> <animal1> sitting on my desk. "
    "I asked it to explain the meaning of <noun1>. "
    "Instead, it started <verb_ending_in_ing1> and threw <plural_noun1> at the students. "
    "I resigned before lunchtime.",

    "9. The Zombie Apocalypse\n"
    "The zombie apocalypse began after a scientist accidentally mixed <food1> with <liquid1>. "
    "I grabbed my <noun1> and ran toward <place1>. "
    "Unfortunately, my survival partner was a <adjective1> zombie who loved dancing. "
    "We survived by hiding inside a supermarket.",

    "10. The Job Interview\n"
    "I arrived at <company_name1> for an interview with <person1>. "
    "They asked me about my greatest skill. "
    "I confidently replied, '<verb_ending_in_ing1> while holding a <noun1>!' "
    "The interviewer looked <adjective1> and immediately offered me the job.",

    "11. The Haunted Shopping Mall\n"
    "I visited <place1> to buy a <noun1>. "
    "Suddenly, a <adjective1> ghost appeared and shouted '<exclamation1>!' "
    "I started <verb_ending_in_ing1> while the ghost chased me. "
    "I have never gone shopping again.",

    "12. The World's Worst Detective\n"
    "Detective <person1> was investigating the disappearance of a <noun1>. "
    "They immediately arrested a <adjective1> <animal1> without asking any questions. "
    "After <number1> hours, they discovered the missing object inside their own shoe. "
    "The detective received an award for being the world's most useless investigator."
]

story = choice(stories)
words = list(dict.fromkeys(re.findall(r"<.*?>", story)))

answers = {}

for word in words:
    answer = input(f"Enter a word for {word}: ").strip()
    while not answer:
        print("Word cannot be empty.")
        answer = input(f"Enter a word for {word}: ").strip()

    answers[word] = answer

for word in words:
    story = story.replace(word, answers[word])

print(story)