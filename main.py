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
from leaderboard import (
    init_records, get_records, save_records,
    show_leaderboard, update_level_record, update_overall_record
)

# each level maps to (max range, max optimal guesses)
LEVELS = {
    1: (50,6),
    2: (100,7),
    3: (200,8),
    4: (300,9)
}

#no. of tries
MAX_TRIES = 3


def play_level(level):
    max_range, optimal = LEVELS[level]

    print(f"\nLevel - {level}")
    print(f"Range: (1 - {max_range})")
    print(f"Optimal guess: {optimal}\n")

    flag = input("Would you like to play this level? (y/n): ").strip().lower()
    if flag=="n":
        return -1,optimal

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
            print("Your guess is low!, guess higher number ⬆️...")
        else:
            print("Your guess is high!, guess lower number ⬇️...")

    return cnt,optimal



def main():
    init_records()
    records = get_records()

    show_leaderboard(records)

    name = input("Enter your name: ")
    total_guesses = 0
    level = 1

    while level<=len(LEVELS):
        tries = 0
        cleared = False

        while tries < MAX_TRIES:
            tries += 1
            cnt, optimal = play_level(level)

            if cnt == -1:
                break

            records = update_level_record(records, level, cnt, name)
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


    records = update_overall_record(records, total_guesses, name)
    save_records(records)
    show_leaderboard(records)

    print(f"🎯 Total guesses: {total_guesses}")
    print("\n🔥 CONGRATULATIONS! YOU COMPLETED ALL 4 LEVELS 🔥")



if __name__ == "__main__":
    main()


