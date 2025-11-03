import random


q = [
    "What color is the sky on a clear day?",
    "How many legs does a typical chair have?",
    "What do cows usually drink?",
    "What do you use to brush your teeth?",
    "Which one of these can fly?",
    "What do you call frozen water?"
]
a = [
    ["blue", "green", "purple", "yellow"],
    ["four", "two", "six", "eight"],
    ["water", "milk", "cola", "juice"],
    ["toothbrush", "comb", "spoon", "fork"],
    ["bird", "cat", "dog", "elephant"],
    ["ice", "steam", "sand", "wood"]
]
m = [1,5,10,20,50, 100]


def MCheck(mindex):
    print("Your win :", m[mindex], "rupees!")
    mindex += 1
    return mindex

def QCheck(ind):
    print("\nYour first question is -", q[ind])
    print("Your options are:\n")

    v = random.sample(range(len(a[ind])), len(a[ind]))
    for i in range(len(v)):
        print(i + 1, ".", a[ind][v[i]])
    return ind, v


def ACheck(ind, c, mindex):
    actualans = a[ind][0]
    if c == actualans:
        print("Correct answer!")
        mindex = MCheck(mindex)
    else:
        print("Wrong answer! The correct answer is", actualans)
        exit()
    return mindex


def main():
    mindex = 0
    print("Welcome to Kaun Banega 100 ka malik!")
    
    order = random.sample(range(len(q)), len(q))

    for ind in order:
        ind, v = QCheck(ind)
        c = input("Enter your answer: ").strip().lower()
        mindex = ACheck(ind, c, mindex)

    print("Quiz over! Ab jao ghar.")
    print("You won a total of", m[mindex], "rupees!")


main()

