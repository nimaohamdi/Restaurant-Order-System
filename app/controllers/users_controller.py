from app.models.user import User

users = []

def create_user(name, email):
    user = User(name, email)
    users.append(user)
    return user

def get_user_by_email(email):
    for user in users:
        if user.email == email:
            return user
    return None

def get_all_users():
    return users
