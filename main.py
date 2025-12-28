# Perfect Guess Game
#
# This program is a number guessing game with multiple levels.
# Each level has a different range, increasing with levels and a limited number of tries.
#
# The game keeps track of:
# - Best score for each level
# - Best overall score across all levels
#
# Scores are stored in a file so they are saved between runs.

from random import randint

#defining LEVELS
LEVELS = {
    1: (50,6),
    2: (100,7),
    3: (200,8),
    4: (300,9)
}

#no. of tries
MAX_TRIES = 3
RECORD_FILE = "records.txt"


def init_records():
    try:
        with open(RECORD_FILE, 'r') as f:
            if f.read().strip():
                return
    except FileNotFoundError:
        pass

    with open(RECORD_FILE, 'w') as f:
        f.write("OVERALL\n999\nNone\n")
        for i in range(1, len(LEVELS) + 1):
            f.write(f"LEVEL {i}: (1-{LEVELS[i][0]})\n999\nNone\n")



def get_records():
    with open(RECORD_FILE, 'r') as f:
        return f.readlines()



def save_records(lines):
    with open(RECORD_FILE, 'w') as f:
        f.writelines(lines)



def show_leaderboard(lines):
    print("\n===== 🏆 LEADERBOARD 🏆 =====")

    print(f"Overall: {lines[1].strip()} by {lines[2].strip()}")
    for i in range(1,5):
        idx = (i - 1)*3 + 3
        print(
            f"Level {i}: {lines[idx+1].strip()} "
            f"by {lines[idx+2].strip()}"
        )


def play_level(level):
    max_range, optimal = LEVELS[level]

    print(f"\nLevel - {level}")
    print(f"Range: (1 - {max_range})")
    print(f"Optimal guess: {optimal}\n")

    comp = randint(1, max_range)
    cnt = 0
    while True:
        try:
            guess = int(input("Guess the number: "))
        except ValueError:
            print("❌ Please enter a number")
            continue

        if guess<1 or guess>max_range:
            print("❌ Invalid range...")
            continue
        cnt += 1

        if guess == comp:
            print(f"\nYou guessed the number in {cnt} tries!")
            break
        elif guess<comp:
            print("Your guess is low!, guess higher number...")
        else:
            print("Your guess is high!, guess lower number...")

    return cnt,optimal


def update_level_records(lines, level, curr, name):
    idx = (level - 1) * 3 + 3
    best = int(lines[idx + 1])

    if curr < best:
        print(f"🏆 NEW RECORD! - LEVEL {level}")
        lines[idx + 1] = f"{curr}\n"
        lines[idx + 2] = f"{name}\n"

    return lines


def update_overall_records(lines, curr, name):
    best = int(lines[1])

    if curr < best:
        print("🏆 NEW OVERALL RECORD!")
        lines[1] = f"{curr}\n"
        lines[2] = f"{name}\n"

    return lines

def main():
    init_records()
    records = get_records()

    show_leaderboard(records)

    name = input("\nEnter your name: ")
    total_guesses = 0
    level = 1

    while level<=len(LEVELS):
        tries = 0
        cleared = False

        while tries < MAX_TRIES:
            tries += 1
            cnt, optimal = play_level(level)

            records = update_level_records(records, level, cnt, name)
            save_records(records)

            if cnt<=optimal:
                print("\n🎉 Level cleared!\n")
                total_guesses += cnt
                level += 1
                cleared = True
                break
            else:
                if tries < MAX_TRIES:
                    print(f"\n❌ Not optimal. Tries left: {MAX_TRIES-tries}...please try again")

        if not cleared:
            print("\n👋 Game Over. Thanks for playing!")
            return


    records = update_overall_records(records, total_guesses, name)
    save_records(records)
    show_leaderboard(records)

    print(f"🎯 Total guesses: {total_guesses}")
    print("\n🔥 CONGRATULATIONS! YOU COMPLETED ALL 4 LEVELS 🔥")



if __name__ == "__main__":
    main()


