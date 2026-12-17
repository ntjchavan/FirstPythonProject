import asyncio
import httpx

async def get_post(client, post_id):
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"

    response = await client.get(url)

    response.raise_for_status()

    return response.json()


async def main():
    async with httpx.AsyncClient(timeout=10) as client:

        results = await asyncio.gather(
            get_post(client, 1),
            get_post(client, 2),
            get_post(client, 3)
        )

        for result in results:
            print(result["title"])


asyncio.run(main())
