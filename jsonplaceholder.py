"""Python client for JSONPlaceholder — fake REST API for testing."""
import requests

BASE = "https://jsonplaceholder.typicode.com"

class JSONPlaceholderClient:
    def __init__(self, timeout=10):
        self.timeout = timeout

    def _get(self, path, params=None):
        r = requests.get(f"{BASE}{path}", params=params, timeout=self.timeout)
        r.raise_for_status()
        return r.json()

    def posts(self, user_id=None):
        params = {"userId": user_id} if user_id else None
        return self._get("/posts", params)

    def post(self, post_id):
        return self._get(f"/posts/{post_id}")

    def comments(self, post_id=None):
        params = {"postId": post_id} if post_id else None
        return self._get("/comments", params)

    def users(self):
        return self._get("/users")

    def user(self, user_id):
        return self._get(f"/users/{user_id}")

    def todos(self, user_id=None):
        params = {"userId": user_id} if user_id else None
        return self._get("/todos", params)

    def todo(self, todo_id):
        return self._get(f"/todos/{todo_id}")

    def albums(self, user_id=None):
        params = {"userId": user_id} if user_id else None
        return self._get("/albums", params)

    def album(self, album_id):
        return self._get(f"/albums/{album_id}")

    def photos(self, album_id=None):
        params = {"albumId": album_id} if album_id else None
        return self._get("/photos", params)

    def create_post(self, title, body, user_id):
        r = requests.post(f"{BASE}/posts", json={"title": title, "body": body, "userId": user_id}, timeout=self.timeout)
        r.raise_for_status()
        return r.json()

    def update_post(self, post_id, **kwargs):
        r = requests.patch(f"{BASE}/posts/{post_id}", json=kwargs, timeout=self.timeout)
        r.raise_for_status()
        return r.json()

    def delete_post(self, post_id):
        r = requests.delete(f"{BASE}/posts/{post_id}", timeout=self.timeout)
        r.raise_for_status()
        return r.status_code == 200

if __name__ == "__main__":
    c = JSONPlaceholderClient()
    print(f"Posts: {len(c.posts())}, Users: {len(c.users())}, Todos: {len(c.todos())}")
    post = c.post(1)
    print(f"Post 1: {post['title'][:50]}")
