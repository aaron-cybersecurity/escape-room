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

def room_1_locked_vault():
    global score
    print("🔒 Room 1: The Locked Vault - General Security Concepts 🔒\n")
    print("A biometric scanner guards a heavy steel vault.")
    print("To pass, you must prove your understanding of security fundamentals.\n")

    f1 = ask_question(
        "🧩 Puzzle 1: CIA Triad\nWhich scenario BEST reflects a breach of INTEGRITY?\n"
        "A. A user cannot access a file due to permission issues.\n"
        "B. A document was altered without authorization.\n"
        "C. An attacker eavesdrops on an encrypted conversation.\n"
        "D. A server is down during peak hours.",
        "B",
        "Think about unauthorized changes to trusted data.",
        "IGR"
    )

    f2 = ask_question(
        "🧩 Puzzle 2: Security Controls\nWhich of the following is a PREVENTIVE control?\n"
        "A. Security cameras\n"
        "B. Audit logs\n"
        "C. Biometric access lock\n"
        "D. Incident response plan",
        "C",
        "A preventive control stops something from happening in the first place.",
        "PR3"
    )

    f3 = ask_question(
        "🧩 Puzzle 3: Least Privilege\nAn intern needs access only to training materials.\n"
        "What BEST follows the principle of least privilege?\n"
        "A. Grant full user access\n"
        "B. Assign admin rights for setup\n"
        "C. Provide read-only access to training folder\n"
        "D. Use shared login credentials",
        "C",
        "Only give what's necessary — no more, no less.",
        "L35"
    )

    print("🎉 You've collected all vault fragments!")
    print("Enter the full escape code (format: IGRPR3L35)")
    final_code = input("Enter code: ").strip().upper()
    if final_code == "IGRPR3L35":
        print("🔓 Vault unlocked. You advance to the next room!")
    else:
        print("❌ Incorrect code. The vault remains sealed.")

    print(f"🏁 Room complete. Your score: {score} points.")
    return score

if __name__ == "__main__":
    room_1_locked_vault()
