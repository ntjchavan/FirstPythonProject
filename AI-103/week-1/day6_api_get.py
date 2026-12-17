
import requests


class PostService:

    def __init__(self, base_url):
        self.base_url = base_url

    def get_post(self, post_id):

        url = f"{self.base_url}/posts/{post_id}"

        try:
            response = requests.get(url, timeout=10)

            response.raise_for_status()

            data = response.json()

            return {
                "id": data["id"],
                "title": data["title"],
                "body": data["body"]
            }

        except requests.exceptions.Timeout:
            print("Request timed out.")

        except requests.exceptions.RequestException as error:
            print("API error:", error)

        except (ValueError, KeyError) as error:
            print("Invalid response:", error)

        return None


def main():

    service = PostService(
        "https://jsonplaceholder.typicode.com"
    )

    result = service.get_post(1)

    if result:
        print("Post ID:", result["id"])
        print("Title:", result["title"])
        print("Body:", result["body"])


if __name__ == "__main__":
    main()
