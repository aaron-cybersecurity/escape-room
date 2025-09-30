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

def boss_room_final_audit():
    global score
    print("👑 Boss Room: The Final Audit - Risk Management & Governance 👑\n")
    print("An auditor awaits. It’s time to prove your Security+ mastery.\n")

    f1 = ask_question(
        "🧩 Puzzle 1: Risk Assessment\nA medium-likelihood, high-impact server vulnerability is discovered.\n"
        "What is the BEST next step?\n"
        "A. Ignore it due to medium likelihood\n"
        "B. Patch the server or apply compensating controls\n"
        "C. Decommission the entire server\n"
        "D. Disable user access entirely",
        "B",
        "Balance likelihood with impact. Don’t ignore it.",
        "R15"
    )

    f2 = ask_question(
        "🧩 Puzzle 2: Frameworks\nWhich framework includes Identify, Protect, Detect, Respond, and Recover?\n"
        "A. ISO 27001\n"
        "B. NIST Cybersecurity Framework\n"
        "C. PCI DSS\n"
        "D. HIPAA",
        "B",
        "It’s a popular U.S. framework from NIST.",
        "NCF"
    )

    f3 = ask_question(
        "🧩 Puzzle 3: Policies\nWhich policy outlines acceptable use of company devices?\n"
        "A. Password Policy\n"
        "B. Privacy Policy\n"
        "C. Acceptable Use Policy (AUP)\n"
        "D. Remote Access Policy",
        "C",
        "Think about general rules for company-owned assets.",
        "AUP"
    )

    print("🎉 You've collected all audit fragments!")
    print("Enter the full final audit code (format: R15NCFAUP)")
    final_code = input("Enter code: ").strip().upper()
    if final_code == "R15NCFAUP":
        print("🏆 FINAL SUCCESS: You’ve passed the audit and mastered Security+ domains!")
    else:
        print("❌ Incorrect code. The auditor shakes their head...")

    print(f"🏁 Room complete. Your score: {score} points.")
    return score

if __name__ == "__main__":
    boss_room_final_audit()
