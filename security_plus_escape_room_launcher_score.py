import os

def launch_room_with_score(file_name):
    try:
        global total_score
        print(f"\n▶ Launching {file_name}...")
        # Use exec to run the selected file and get its returned score
        local_vars = {}
        with open(file_name, "r") as f:
            code = f.read()
            exec(code, {}, local_vars)
        # Find and call the room function
        for key in local_vars:
            if key.startswith("room_") or key.startswith("boss_"):
                result = local_vars[key]()
                if isinstance(result, int):
                    total_score += result
    except Exception as e:
        print(f"Error running {file_name}: {e}")

def main():
    global total_score
    total_score = 0

    room_files = {
        "1": "security_plus_escape_room_room1_locked_vault_score.py",
        "2": "security_plus_escape_room_room2_infected_workstation_score.py",
        "3": "security_plus_escape_room_room3_firewall_maze_score.py",
        "4": "security_plus_escape_room_room4_alert_storm_score.py",
        "5": "security_plus_escape_room_room5_identity_gate_score.py",
        "6": "security_plus_escape_room_boss_room_final_audit_score.py"
    }

    while True:
        print("\n🎮 Security+ Escape Room Launcher 🎮")
        print("Select a room to enter:")
        print("1. Room 1: The Locked Vault")
        print("2. Room 2: The Infected Workstation")
        print("3. Room 3: The Firewall Maze")
        print("4. Room 4: The Alert Storm")
        print("5. Room 5: The Identity Gate")
        print("6. Boss Room: The Final Audit")
        print("0. Exit")
        print(f"🏆 Total Score: {total_score} points")

        choice = input("Enter your selection (0-6): ").strip()
        if choice == "0":
            print(f"👋 Exiting the escape room. Final Score: {total_score} points. Stay sharp, Agent!")
            break
        elif choice in room_files:
            launch_room_with_score(room_files[choice])
        else:
            print("❌ Invalid selection. Please enter a number from 0 to 6.")

if __name__ == "__main__":
    main()
