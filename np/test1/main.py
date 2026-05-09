import numpy as np
import timeit
import time

def take_time(func, *args, **kwargs):
    def wrapper():
        start = time.time()   
        func(*args,**kwargs)
        end = time.time()
        print(f" finished time is {round(end - start,5)}")
    return wrapper

@take_time
def multply2():
    array = [x for x in range(1_000_000)]
    for i in range(len(array)):
        array[i] **= 2
    return array

@take_time
def np2():
    array = np.arange(1_000_000)
    array **= 2
    return array





multply2()
np2()


