import hashlib   
import secrets   
from typing import Optional, Dict   

class User:   
    def __init__(self, username: str, email: str):   
        self.username = username   
        self.email = email   
        self.password_hash = None   
        self.token = None   

class AuthManager:   
    def __init__(self):   
        self.users: Dict[str, User] = {}   

    def hash_password(self, password: str) -> str:   
        return hashlib.sha256(password.encode()).hexdigest()   

    def register(self, username: str, email: str, password: str) -> bool:   
        if username in self.users:   
            return False   
        user = User(username, email)   
        user.password_hash = self.hash_password(password)   
        self.users[username] = user   
        return True   

    def login(self, username: str, password: str) -> Optional[str]:   
        user = self.users.get(username)   
        if not user:   
            return None   
        if user.password_hash != self.hash_password(password):   
            return None   
        user.token = secrets.token_hex(32)   
        return user.token   

    def logout(self, username: str) -> bool:   
        user = self.users.get(username)   
        if user:   
            user.token = None   
            return True   
        return False   

    def verify_token(self, username: str, token: str) -> bool:   
        user = self.users.get(username)   
        if user and user.token == token:   
            return True   
        return False   

    def get_user(self, username: str) -> Optional[User]:   
        return self.users.get(username)   
