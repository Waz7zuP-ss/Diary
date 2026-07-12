#my first diary
import datetime
print("What do you want to do?")
print("1- New note")
print("2- Read all notes")
choose = input("1 or 2")
if choose == "1":
    now = datetime.datetime.now()
    date_strafe = now.strftime("%d.%m.%Y")
    time_strafe = now.strftime("%H.%M")
    note = input("how was your day?")
    full_note = f"[{date_strafe} {time_strafe}]{note}"
    file = open("дневник.txt", "a")
    file.write(full_note + "\n")
    file.close()
    print("note added!")
elif choose == "2":
    print("\n=== Your Notes ===\n")
    file = open("дневник.txt", "r", encoding="utf-8")
    all_lines = file.readlines()
    file.close()
    for line in all_lines:
        print(line.strip())
else:
    print("I said 1 or 2, choose again.")
    
