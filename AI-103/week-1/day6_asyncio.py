import asyncio

async def call_api(name):
    print("Calling", name)

    await asyncio.sleep(2)

    print("Completed", name)


async def main():
    await asyncio.gather(
        call_api("API 1"),
        call_api("API 2"),
        call_api("API 3")
    )


asyncio.run(main())


# Output
"""
Calling API 1
Calling API 2
Calling API 3
Completed API 1
Completed API 2
Completed API 3
"""
