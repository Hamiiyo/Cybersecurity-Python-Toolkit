import hashlib

def generate_hash(text_input):
    # This acts as the "Meat Grinder"
    # It turns your text (cow) into a hash (burger)
    hashed_result = hashlib.sha256(text_input.encode()).hexdigest()
    print(f"\n[+] YOUR HASH: {hashed_result}")
    return hashed_result

def crack_password(target_hash, wordlist_file):
    print("[-] Opening wordlist...")
    try:
        with open(wordlist_file, "r", encoding="utf-8") as file:
            for line in file:
                word = line.strip()
                hashed_word = hashlib.sha256(word.encode()).hexdigest()
                
                if hashed_word == target_hash:
                    print(f"\n[+] PASSWORD FOUND: {word}")
                    return
                
        print("\n[!] Password not found in list.")
    except FileNotFoundError:
        print("[!] Error: Could not find the wordlist file!")

# --- MAIN MENU ---
if __name__ == "__main__":
    print("--- SHA-256 Toolkit ---")
    print("1. Generate a Hash (Turn Text -> Hash)")
    print("2. Crack a Hash (Guess Hash -> Text)")
    
    choice = input("Select Option (1 or 2): ")
    
    if choice == "1":
        text = input("Enter the word you want to hash: ")
        generate_hash(text)
        
    elif choice == "2":
        target = input("Enter the target SHA-256 Hash: ")
        w_list = input("Enter name of wordlist file: ")
        crack_password(target, w_list)
    
    else:
        print("Invalid choice!")