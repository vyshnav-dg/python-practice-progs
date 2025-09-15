def gen(n):
    num = 5
    while num <= n:
        if num % 5 == 0 or num % 7 == 0:
            yield num
        num += 1

if __name__ == "__main__":
    n = int(input())
    for i in gen(n):
        print(i, end=", ")