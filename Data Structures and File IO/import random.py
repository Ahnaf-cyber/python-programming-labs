import random

articles = ("A", "THE")
nouns = ("BOY", "GIRL", "BAT", "BALL")
verbs = ("HIT", "SAW", "LIKED")
prepositions = ("WITH", "BY")


def nounPhrase():
    return random.choice(articles) + " " + random.choice(nouns)

def prepositionalPhrase():
    return random.choice(prepositions) + " " + nounPhrase()

def verbPhrase():

    return random.choice(verbs) + " " + nounPhrase() + " " + prepositionalPhrase()

def sentence():
    return nounPhrase() + " " + verbPhrase()


def main():
    try:
        number = int(input("Enter the number of sentences: "))
        print("-" * 30)
        
        for count in range(number):
            print(f"{count + 1}: {sentence()}")
            
    except ValueError:
        print("Please enter a valid whole number.")

if __name__ == "__main__":
    main()