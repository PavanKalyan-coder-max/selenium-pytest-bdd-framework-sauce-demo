class TokenManager:

    @staticmethod
    def get_bearer_token(token):

        if not token:
            raise ValueError("Authentication token cannot be empty")

        return {
            "Authorization": f"Bearer {token}"
        }