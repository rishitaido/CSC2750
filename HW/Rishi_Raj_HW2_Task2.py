import hashlib

class PasswordManager:
    def __init__(self):
        self.hash_table = {}

    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    def save_password(self, username, password):
        if username in self.hash_table:
            return "Username already taken."
        self.hash_table[username] = self.hash_password(password)
        return "Password saved successfully."

    def compare_password(self, username, password):
        if username not in self.hash_table:
            return "Username not found."
        return self.hash_password(password) == self.hash_table[username]

    def change_password(self, username, current_password, new_password):
        if not self.compare_password(username, current_password):
            return "Current password is incorrect."
        self.hash_table[username] = self.hash_password(new_password)
        return "Password updated successfully."

# Example usage:
manager = PasswordManager()
print(manager.save_password("user1", "password123"))
print(manager.save_password("user1", "newpassword456"))
print(manager.save_password("user2", "securepassword456"))

print(manager.compare_password("user1", "password123"))
print(manager.compare_password("user1", "wrongpassword"))
print(manager.compare_password("user3", "sny_password"))

print(manager.change_password("user1", "password123", "newpassword456"))
