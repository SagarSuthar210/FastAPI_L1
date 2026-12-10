import asyncio

async def work(delay):

    await asyncio.sleep(delay)
    print("done")

async def main():
    await asyncio.gather(work(1), work(2))

asyncio.run(main())