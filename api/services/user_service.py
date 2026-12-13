from api.endpoints.user_endpoints import UserEndpoints


class UserService:

    def __init__(self, api_client):
        self.api_client = api_client

    def get_users(self):
        return self.api_client.get(UserEndpoints.USERS)

    def get_user_by_id(self, user_id):
        endpoint = UserEndpoints.USER_BY_ID.format(user_id=user_id)
        return self.api_client.get(endpoint)

    def create_user(self, payload):
        return self.api_client.post(
            UserEndpoints.USERS,
            json=payload
        )

    def update_user(self, user_id, payload):
        endpoint = UserEndpoints.USER_BY_ID.format(user_id=user_id)

        return self.api_client.put(
            endpoint,
            json=payload
        )

    def partial_update_user(self, user_id, payload):
        endpoint = UserEndpoints.USER_BY_ID.format(user_id=user_id)

        return self.api_client.patch(
            endpoint,
            json=payload
        )

    def delete_user(self, user_id):
        endpoint = UserEndpoints.USER_BY_ID.format(user_id=user_id)

        return self.api_client.delete(endpoint)

    def get_users_by_username(self, username):
        params = {
            "username": username
        }

        return self.api_client.get(
            UserEndpoints.USERS,
            params=params
        )

    def get_posts_by_filters(self, user_id, post_id):
        params = {
            "userId": user_id,
            "id": post_id
        }

        return self.api_client.get(
            "/posts",
            params=params
        )

    def get_posts_by_user_id(self, user_id):
        params = {
            "userId": user_id
        }

        return self.api_client.get(
            UserEndpoints.POSTS,
            params=params
        )