import random
import string

def generate_password(length=12):
    """Generate strong password"""
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    password = ''.join(random.choice(chars) for _ in range(length))
    return password

def main():
    print("Password Generator")
    print("-" * 20)
    
    while True:
        try:
            length = int(input("Length (8-32) [12]: ") or "12")
            if 8 <= length <= 32:
                break
            print("Use 8-32 characters")
        except:
            print("Enter a number")
    
    password = generate_password(length)
    print(f"\nPassword: {password}")
    print(f"Length: {length}")
    
    again = input("\nAnother? (y/n): ").lower()
    if again == 'y':
        main()

if __name__ == "__main__":
    main()
