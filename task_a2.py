import requests
from collections import Counter


BASE_URL = "https://jsonplaceholder.typicode.com"


def fetch_posts():
    try:
        response = requests.get(f"{BASE_URL}/posts", timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching posts: {e}")
        return None


def fetch_user(user_id):
    try:
        response = requests.get(
            f"{BASE_URL}/users/{user_id}",
            timeout=10
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching user details: {e}")
        return None


def count_posts(posts):
    counter = Counter(post["userId"] for post in posts)

    print("--- Posts per user (sorted by count) ---")

    for user_id, count in sorted(
        counter.items(),
        key=lambda x: x[1],
        reverse=True
    ):
        print(f"User {user_id}: {count} posts")

    return counter


def top_contributor(counter):
    return max(counter.items(), key=lambda x: x[1])


def posts_with_qui(posts):
    result = [
        post["title"]
        for post in posts
        if "qui" in post["title"].lower()
    ]

    print("\n--- Posts with 'qui' in title ---")
    print(f"Count: {len(result)}")
    print("Titles:")

    for title in result:
        print(f" - {title}")


def main():
    posts = fetch_posts()

    if posts is None:
        return

    counter = count_posts(posts)

    user_id, total_posts = top_contributor(counter)

    user = fetch_user(user_id)

    if user:
        print("\n--- Top contributor ---")
        print(f"Name: {user['name']}")
        print(f"Email: {user['email']}")
        print(f"Company: {user['company']['name']}")
        print(f"Posts: {total_posts}")

    posts_with_qui(posts)


if __name__ == "__main__":
    main()