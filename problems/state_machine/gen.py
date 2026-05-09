
def sapo():
    for x in range(100):
        yield x

def algo():
    yield from sapo()


for x in algo():
    print(x)
