users = {}

def add_user(user_id, name, age, interests):
    if user_id in users:
        print("User ID already exists!")
        return

    users[user_id] = {
        "name": name,
        "age": age,
        "interests": interests
    }

    print(f"User {name} added successfully!")


def get_user_profile(user_id):
    if user_id not in users:
        print("User not found!")
        return

    print("\n===== USER PROFILE =====")
    print(f"User ID   : {user_id}")
    print(f"Name      : {users[user_id]['name']}")
    print(f"Age       : {users[user_id]['age']}")
    print(f"Interests : {', '.join(users[user_id]['interests'])}")


def update_user_profile(user_id, name=None, age=None, interests=None):
    if user_id not in users:
        print("User not found!")
        return

    if name:
        users[user_id]["name"] = name

    if age:
        users[user_id]["age"] = age

    if interests:
        users[user_id]["interests"] = interests

    print("Profile updated successfully!")