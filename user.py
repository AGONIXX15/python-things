
class User:
    def __init__(self, username: str):
        self.username = username

    def __str__(self):
        return f"{self.username}"
    
    def __repr__(self) -> str:
        return f"User(username={self.username})"



u = User("diego")
print(u)
