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

def room_2_infected_workstation():
    global score
    print("🖥️ Room 2: The Infected Workstation - Threats & Vulnerabilities 🖥️\n")
    print("A monitor flashes a warning: UNAUTHORIZED CONNECTION DETECTED.\n")

    f1 = ask_question(
        "🧩 Puzzle 1: Phishing\nAn employee received an email with this link: http://hr-acmeco.benefits-info.com\n"
        "Which BEST describes the threat?\n"
        "A. Spear Phishing using a lookalike domain\n"
        "B. Whaling attack\n"
        "C. Social engineering by phone\n"
        "D. Business Email Compromise",
        "A",
        "Look for domain deception targeting an individual.",
        "SP4"
    )

    f2 = ask_question(
        "🧩 Puzzle 2: Malware Behavior\nOutbound traffic detected on port 4444.\n"
        "What type of malware is likely responsible?\n"
        "A. Keylogger\n"
        "B. Rootkit\n"
        "C. Backdoor\n"
        "D. Logic bomb",
        "C",
        "Port 4444 is commonly used for reverse shells or remote access.",
        "B4C"
    )

    f3 = ask_question(
        "🧩 Puzzle 3: Zero-Day Vulnerabilities\nA critical vulnerability has no known patch yet.\n"
        "What’s the BEST immediate action?\n"
        "A. Wait for vendor patch\n"
        "B. Disconnect vulnerable systems\n"
        "C. Disable antivirus\n"
        "D. Reboot systems",
        "B",
        "Containment is crucial before a patch is released.",
        "D1S"
    )

    print("🎉 You've collected all threat fragments!")
    print("Enter the full escape code (format: SP4B4CD1S)")
    final_code = input("Enter code: ").strip().upper()
    if final_code == "SP4B4CD1S":
        print("🔓 Connection terminated. You're safe to proceed!")
    else:
        print("❌ Incorrect code. The system remains compromised.")

    print(f"🏁 Room complete. Your score: {score} points.")
    return score

if __name__ == "__main__":
    room_2_infected_workstation()
