import random

def pick_ball_experiments():
    balls =['Blue', 'Red', 'Green']

    numberofballs = len(balls)

    # probability of getting a red ball

    probabilityofgettingred = balls.count('Red') /  numberofballs
    print("Probability of Picking Red Ball is:",probabilityofgettingred )

    # flipping coins randomly
    result = random.choice(balls)
    if result == 'Red':
        return 'Red Ball wa'