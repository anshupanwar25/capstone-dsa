
from profiles import *
from network_graph import *
from algorithms import *
from sorting import *

# DEMO DATA

def demo_data():

    # ADD USERS
    add_user("u101", "Anshu", 20, ["music", "tech"])
    add_user("u102", "Riya", 21, ["gaming", "music"])
    add_user("u103", "Raj", 22, ["sports", "tech"])
    add_user("u104", "Kunal", 23, ["coding", "movies"])
    add_user("u105", "Priya", 20, ["dance", "music"])
    add_user("u106", "Arjun", 24, ["tech", "coding"])

    # UPDATE USERS
    update_user_profile("u101", age=21)
    update_user_profile("u105", interests=["dance", "music", "travel"])

    # DISPLAY USERS
    get_user_profile("u101")
    get_user_profile("u102")
    get_user_profile("u103")

    # FRIENDSHIPS
    add_friendship("u101", "u102")
    add_friendship("u101", "u103")
    add_friendship("u102", "u104")
    add_friendship("u103", "u105")
    add_friendship("u104", "u106")
    add_friendship("u105", "u106")
    add_friendship("u102", "u105")
    add_friendship("u101", "u106")

    # REMOVE ONE CONNECTION
    remove_friendship("u102", "u104")

    # SHOW FRIENDS
    get_friends("u101")
    get_friends("u105")

    # BFS
    print("\n===== BFS SHORTEST PATH =====")
    path1 = bfs_shortest_path(graph, "u101", "u105")
    print("Path from u101 to u105:", path1)

    path2 = bfs_shortest_path(graph, "u102", "u106")
    print("Path from u102 to u106:", path2)

    # DFS
    print("\n===== DFS DEPTH SEARCH =====")
    print("Depth 2 from u101:")
    dfs_depth_search(graph, "u101", 2)

    # FRIEND SUGGESTIONS
    print("\n===== FRIEND SUGGESTIONS =====")
    suggest_friends("u101")


# FRIEND SUGGESTION

def suggest_friends(user_id):

    if user_id not in users:
        print("User not found!")
        return

    current_interests = users[user_id]["interests"]
    current_friends = graph.get(user_id, [])

    suggestions = []

    for other_user in users:

        if other_user == user_id:
            continue

        if other_user in current_friends:
            continue

        other_interests = users[other_user]["interests"]

        common = len(
            set(current_interests) &
            set(other_interests)
        )

        suggestions.append((other_user, common))

    sorted_suggestions = insertion_sort(suggestions)

    print(f"\nTop suggestions for {user_id}:")

    for user, score in sorted_suggestions[:5]:
        print(f"{user} -> Common Interests Score: {score}")


# CLI MENU

def menu():

    while True:

        print("\n===== SOCIAL NETWORK EXPLORER =====")
        print("1. Add User")
        print("2. View User Profile")
        print("3. Update User Profile")
        print("4. Add Friendship")
        print("5. Remove Friendship")
        print("6. Show Connections")
        print("7. Shortest Path (BFS)")
        print("8. Friends of Friends (DFS)")
        print("9. Friend Suggestions")
        print("10. Demo Mode")
        print("11. Exit")

        choice = input("Enter choice: ")

        if choice == "1":

            user_id = input("Enter User ID: ")
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            interests = input("Enter interests separated by comma: ").split(",")

            add_user(user_id, name, age, interests)

        elif choice == "2":

            user_id = input("Enter User ID: ")
            get_user_profile(user_id)

        elif choice == "3":

            user_id = input("Enter User ID: ")
            name = input("Enter new name: ")
            age = int(input("Enter new age: "))
            interests = input("Enter new interests separated by comma: ").split(",")

            update_user_profile(user_id, name, age, interests)

        elif choice == "4":

            user1 = input("Enter first user: ")
            user2 = input("Enter second user: ")

            add_friendship(user1, user2)

        elif choice == "5":

            user1 = input("Enter first user: ")
            user2 = input("Enter second user: ")

            remove_friendship(user1, user2)

        elif choice == "6":

            user_id = input("Enter User ID: ")
            get_friends(user_id)

        elif choice == "7":

            start = input("Start User: ")
            target = input("Target User: ")

            path = bfs_shortest_path(graph, start, target)

            print("Shortest Path:", path)

        elif choice == "8":

            start = input("Start User: ")
            depth = int(input("Enter depth: "))

            dfs_depth_search(graph, start, depth)

        elif choice == "9":

            user_id = input("Enter User ID: ")
            suggest_friends(user_id)

        elif choice == "10":

            demo_data()

        elif choice == "11":

            print("Exiting program...")
            break

        else:
            print("Invalid choice!")



menu()
