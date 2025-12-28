LEVELS = {
    1: (50,6),
    2: (100,7),
    3: (200,8),
    4: (300,9)
}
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

    if int(lines[1]) == 9999:
        print("OVERALL: Not set")
    else:
        print(f"OVERALL: {lines[1].strip()} by {lines[2].strip()}")

    print("----------------------------")
    for lvl in range(1,5):
        idx = (lvl - 1)*3 + 3
        if int(lines[idx+1]) == 999:
            print(f"Level {lvl}: Not set")
        else:
            print(
                f"LEVEL {lvl}: {lines[idx+1].strip()} "
                f"by {lines[idx+2].strip()}"
            )
    print("=============================\n")


def update_level_record(lines, level, curr, name):
    idx = (level - 1) * 3 + 3
    best = int(lines[idx + 1])

    if curr < best:
        print(f"🏆 NEW RECORD! - LEVEL {level}")
        lines[idx + 1] = f"{curr}\n"
        lines[idx + 2] = f"{name}\n"

    return lines



def update_overall_record(lines, curr, name):
    best = int(lines[1])

    if curr < best:
        print("🏆 NEW OVERALL RECORD!")
        lines[1] = f"{curr}\n"
        lines[2] = f"{name}\n"

    return lines