#head recursion, 1st job then function

count = 0

def func():
    global count

    if count == 4:
        return

    print("meg")
    count += 1
    func()

ans = func()


or


def func(count):
    if count == 4:
        return

    print("meg")
    func(count + 1)

ans = func(0)
