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

def room_5_identity_gate():
    global score
    print("🛂 Room 5: The Identity Gate - Identity and Access Management (IAM) 🛂\n")
    print("You stand before a locked digital vault. Identity verification is key.\n")

    f1 = ask_question(
        "🧩 Puzzle 1: Authentication Methods\nWhich of the following is **something you are**?\n"
        "A. Password\n"
        "B. PIN code\n"
        "C. Smart card\n"
        "D. Fingerprint",
        "D",
        "Think biometrics — physical characteristics.",
        "BIO"
    )

    f2 = ask_question(
        "🧩 Puzzle 2: Access Control Models\nWhich model grants access based on job role?\n"
        "A. DAC\n"
        "B. RBAC\n"
        "C. MAC\n"
        "D. ABAC",
        "B",
        "Roles define access in organizations.",
        "RB4"
    )

    f3 = ask_question(
        "🧩 Puzzle 3: Multifactor Authentication\nWhich combo is true **multifactor** auth?\n"
        "A. Password + PIN\n"
        "B. Retina scan + fingerprint\n"
        "C. Password + fingerprint\n"
        "D. PIN + security question",
        "C",
        "Mix categories — like something you know + something you are.",
        "MFA"
    )

    print("🎉 You've collected all identity fragments!")
    print("Enter the full escape code (format: BIORB4MFA)")
    final_code = input("Enter code: ").strip().upper()
    if final_code == "BIORB4MFA":
        print("🔓 Identity confirmed. Access granted. You’re through the gate!")
    else:
        print("❌ Incorrect code. Identity verification failed.")

    print(f"🏁 Room complete. Your score: {score} points.")
    return score

if __name__ == "__main__":
    room_5_identity_gate()
