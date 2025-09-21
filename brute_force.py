
import time

# Function to load usernames and their correct passwords
def load_passwords():
    passwords = {}
    try:
        with open("password.txt", "r") as file:
            for line in file:
                # Skip empty lines
                if line.strip():
                    username, password = line.strip().split(":")
                    passwords[username] = password
    except FileNotFoundError:
        print("[!] Error: 'password.txt' file not found.")
        exit()
    return passwords

# Function to brute-force a given username
def brute_force_attack(username, actual_password):
    try:
        with open("wordlist.txt", "r") as file:
            attempts = 0
            start_time = time.time()

            for line in file:
                guess = line.strip()
                attempts += 1

                if guess == actual_password:
                    end_time = time.time()
                    print(f"\n[+] Username: {username}")
                    print(f"[+] Password found: {guess} in {attempts} attempts")
                    print(f"Time taken: {round(end_time - start_time, 2)} seconds")
                    return True
                else:
                    print(f"[-] Tried: {guess}")

            print("\n[!] Password not found in wordlist.")
            return False

    except FileNotFoundError:
        print("[!] Error: 'wordlist.txt' file not found.")
        exit()

# Main function
def main():
    print("=== Safe Brute-Force Password Cracker ===")

    credentials = load_passwords()

    # Ask user for username
    username = input("Enter username: ").strip()

    if username in credentials:
        print(f"[+] Username '{username}' found. Starting brute-force attack...\n")
        brute_force_attack(username, credentials[username])
    else:
        print(f"[!] Username '{username}' not found in the system.")

if __name__ == "__main__":
    main()
