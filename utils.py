import random


def roll_dice():
    dice = ["1", "2", "3", "4", "5", "6"]
    t = random.choice(dice)
    return t


def generate_compliment():
    compliment = ["який ти крутий", "ти гарний", "ты не красивый"]
    n = random.choice(compliment)
    return n


def paper_scissors_rock():
    take = ["🪨", "✂️" "📄"]
    h = random.choice(take)
    return h


def generate_password():
    password = random.randint(10000000, 99999999)
    return password


b = generate_password()
print(b)


def generate_wish():
    wish = ["ты получишь 2 за контрольную", "ты ", "1355468097"]
    y = random.choice(wish)
    return y


def predict_future():
    reta = ["ты  look в коробку сегодня)", "у тебя будет прекрасный день"]
    p = random.choice(reta)
    return p
