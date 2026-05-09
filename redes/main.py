from concurrent.futures import ThreadPoolExecutor
from time import sleep


def task(i: int):
    print(f"empezamos a hacer la tarea {i}")
    sleep(3)
    print(f"finalizada la tarea {i}")


with ThreadPoolExecutor(max_workers=12) as executor:
    for i in range(12):
        executor.submit(task, i)
