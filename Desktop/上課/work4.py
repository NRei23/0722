import asyncio

async def task1():
    await asyncio.sleep(3)
    print("Task 1 完成")

async def task2():
    await asyncio.sleep(1)
    print("Task 2 完成")

async def main():
    await asyncio.gather(
        task1(),
        task2()
    )

asyncio.run(main())