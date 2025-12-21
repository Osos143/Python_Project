import hashlib

class Login:
    def __init__(self, username: str, password: str):
        self.username = username
        self._password_hash = self._hash(password)

    def _hash(self, password: str) -> str:
        return hashlib.sha256(password.encode()).hexdigest()

    def authenticate(self, input_username: str, input_password: str) -> bool:
        return self.username == input_username and self._password_hash == self._hash(input_password)

    def change_password(self, old_password: str, new_password: str) -> bool:
        if self._password_hash != self._hash(old_password):
            return False
        if old_password == new_password:
            return False
        self._password_hash = self._hash(new_password)
        return True

    def display_info(self) -> str:
        return (
        f"Username: {self.username}\n"
        f"Password Hash: {self._password_hash}"
        )



def main():
    # Create users (simple demo)
    user1 = Login("Osama", "pass123")
    user2 = Login("Mohab", "pass456")

    # Choose which user you want to use (simple selection)
    print("Choose user:")
    print("1) Osama")
    print("2) Mohab")
    choice = input("Enter 1 or 2: ").strip()

    if choice == "1":
        user = user1
    elif choice == "2":
        user = user2
    else:
        print("Invalid choice. Exiting.")
        return

    while True:
        print("\n=== Menu ===")
        print("1) Login")
        print("2) Change Password")
        print("3) Show Info")
        print("4) Exit")

        option = input("Choose an option: ").strip()

        if option == "1":
            u = input("Enter username: ").strip()
            p = input("Enter password: ").strip()

            if user.authenticate(u, p):
                print("✅ You are logged in!")
            else:
                print("❌ Wrong username or password!")

        elif option == "2":
            old_p = input("Enter old password: ").strip()
            new_p = input("Enter new password: ").strip()

            if user.change_password(old_p, new_p):
                print("✅ Password changed successfully!")
            else:
                print("❌ Failed to change password (wrong old password or same new password).")

        elif option == "3":
            print(user.display_info())

        elif option == "4":
            print("Goodbye.")
            break

        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()
