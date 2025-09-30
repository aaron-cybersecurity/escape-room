score = 0

def use_hint(hint_text):
    global score
    score -= 2
    print(f"💡 Hint: {hint_text}")
    print("(-2 points)")

def ask_question(prompt, correct_answer, hint_text, fragment):
    global score
    while True:
        print(prompt)
        answer = input("Your answer (A/B/C/D or 'hint'): ").strip().upper()
        if answer == "HINT":
            use_hint(hint_text)
            continue
        elif answer == correct_answer:
            print(f"✅ Correct! Code fragment acquired: {fragment} (+10 points)\n")
            score += 10
            return fragment
        else:
            print("❌ Incorrect. Try again. (-5 points)\n")
            score -= 5

def room_4_alert_storm():
    global score
    print("🌩️ Room 4: The Alert Storm - Security Operations 🌩️\n")
    print("Monitors are blinking. Alerts are flooding in. Triage and respond!\n")

    f1 = ask_question(
        "🧩 Puzzle 1: Incident Response\nWhat is the FIRST step in an incident response process?\n"
        "A. Containment\n"
        "B. Eradication\n"
        "C. Recovery\n"
        "D. Identification",
        "D",
        "Before you act, you must be sure an incident has occurred.",
        "ID1"
    )

    f2 = ask_question(
        "🧩 Puzzle 2: SIEM Analysis\nSIEM shows repeated failed logins from one IP. What is it?\n"
        "A. Privilege escalation\n"
        "B. Denial of Service (DoS)\n"
        "C. Brute force attack\n"
        "D. Insider threat",
        "C",
        "Think of repeated login failures as a guessing game.",
        "BFA"
    )

    f3 = ask_question(
        "🧩 Puzzle 3: Log Review\nWhich log entry BEST indicates data exfiltration?\n"
        "A. Failed login from internal account\n"
        "B. Large outbound transfer to unknown IP\n"
        "C. USB drive mounted and removed\n"
        "D. Admin password changed",
        "B",
        "Exfiltration = outbound movement of data.",
        "EXF"
    )

    print("🎉 You've collected all alert storm fragments!")
    print("Enter the full escape code (format: ID1BFAEXF)")
    final_code = input("Enter code: ").strip().upper()
    if final_code == "ID1BFAEXF":
        print("🔓 You’ve silenced the alerts. Room secured!")
    else:
        print("❌ Incorrect code. The storm rages on...")

    print(f"🏁 Room complete. Your score: {score} points.")
    return score

if __name__ == "__main__":
    room_4_alert_storm()
