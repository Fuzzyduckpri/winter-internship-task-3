import getpass

def login_system():
    # Predefined credentials (Username: Password)
    credentials = {
        "admin": "p@ssword123",
        "user1": "hello2025",
        "guest": "12345"
    }

    max_attempts = 3
    print("--- Secure Login System ---")

    for attempt in range(1, max_attempts + 1):
        username = input("\nUsername: ").strip()
        
        # getpass hides the password input in most terminals
        # If running in some IDEs (like PyCharm/VSCode), this might act like a normal input
        password = getpass.getpass("Password: ")

        # Validation Logic
        if username in credentials and credentials[username] == password:
            print(f"\n[SUCCESS] Welcome back, {username}!")
            return True # Exit function on success
        else:
            remaining = max_attempts - attempt
            print(f"[FAILURE] Invalid credentials. {remaining} attempts left.")

    print("\n[LOCKED] Too many failed attempts. Please contact support.")
    return False

if __name__ == "__main__":
    login_system()