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

def room_3_firewall_maze():
    global score
    print("🧱 Room 3: The Firewall Maze - Security Architecture & Design 🧱\n")
    print("You step into a glowing grid of network segments. Firewalls surround you.\n")

    f1 = ask_question(
        "🧩 Puzzle 1: Network Segmentation\nWhich BEST describes the purpose of a DMZ?\n"
        "A. To isolate critical internal systems from public access\n"
        "B. To provide encryption for endpoint data\n"
        "C. To block outbound email from internal hosts\n"
        "D. To redirect logs to SIEM systems",
        "A",
        "Think of the zone between trusted and untrusted networks.",
        "DMZ"
    )

    f2 = ask_question(
        "🧩 Puzzle 2: Firewall Configuration\nInternal server is publicly reachable. What caused it?\n"
        "A. Port forwarding enabled on port 443 to internal IP\n"
        "B. Host-based firewall logging disabled\n"
        "C. NAT overload misrouted traffic\n"
        "D. VLAN tags were stripped by a switch",
        "A",
        "Port forwarding can expose internal services externally.",
        "P43"
    )

    f3 = ask_question(
        "🧩 Puzzle 3: Secure Architecture\nWhich describes a zero trust network?\n"
        "A. No authentication required\n"
        "B. Trusts anything inside the network\n"
        "C. Verifies identity and access at every stage\n"
        "D. Routes all traffic through a proxy",
        "C",
        "Assume breach. Always verify.",
        "ZT9"
    )

    print("🎉 You've collected all maze fragments!")
    print("Enter the full escape code (format: DMZP43ZT9)")
    final_code = input("Enter code: ").strip().upper()
    if final_code == "DMZP43ZT9":
        print("🔓 Network route verified. You exit the Firewall Maze!")
    else:
        print("❌ Incorrect code. You're still lost in the maze.")

    print(f"🏁 Room complete. Your score: {score} points.")
    return score

if __name__ == "__main__":
    room_3_firewall_maze()
