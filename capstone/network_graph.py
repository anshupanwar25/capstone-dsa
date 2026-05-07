graph = {}

def add_friendship(user1, user2):
    if user1 not in graph:
        graph[user1] = []

    if user2 not in graph:
        graph[user2] = []

    if user2 not in graph[user1]:
        graph[user1].append(user2)

    if user1 not in graph[user2]:
        graph[user2].append(user1)

    print(f"Friendship added between {user1} and {user2}")


def remove_friendship(user1, user2):
    if user1 in graph and user2 in graph[user1]:
        graph[user1].remove(user2)

    if user2 in graph and user1 in graph[user2]:
        graph[user2].remove(user1)

    print(f"Friendship removed between {user1} and {user2}")


def get_friends(user_id):
    if user_id not in graph:
        print("User not found in network!")
        return

    print(f"\nFriends of {user_id}:")
    for friend in graph[user_id]:
        print(friend)