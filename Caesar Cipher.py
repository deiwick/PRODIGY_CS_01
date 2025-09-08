def caesar_cipher(text, shift, mode):
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            offset = shift if mode == "encrypt" else -shift
            result += chr((ord(char) - base + offset) % 26 + base)
        else:
            result += char
    return result

print("🔐 Caesar Cipher Program (type 'exit' to quit)\n")

while True:
    message = input("Enter your message: ")
    if message.lower() == "exit":
        print("Goodbye! Cipher session ended.")
        break

    try:
        shift_value = int(input("Enter shift value (e.g., 3): "))
        mode = input("Choose mode ('encrypt' or 'decrypt'): ").lower()
        if mode not in ["encrypt", "decrypt"]:
            print("Invalid mode. Please choose 'encrypt' or 'decrypt'.\n")
            continue

        output = caesar_cipher(message, shift_value, mode)
        print(f"Result: {output}\n")

    except ValueError:
        print("Shift value must be a number. Try again.\n")
