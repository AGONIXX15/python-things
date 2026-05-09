import asyncio


async def task(i: int):
    print(f"empezando la tarea {i}")
    await asyncio.sleep(2)
    print(f"finalizando la tarea {i}")
    

async def main():
    await asyncio.gather(
        task(1),
        task(2),
        task(3)
    )


if __name__ == '__main__':
    asyncio.run(main())
