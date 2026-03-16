
def main():
    a = [*map(int, input("1 строка: ").split(',')),
         *map(int, input("2 строка: ").split(','))]
    b = int(input("A или not A(0/1): "))
    c = int(input("B или not B(0/1): "))
    print(f"{a[b+c*2]/sum(a)}")


if __name__ == '__main__':
    main()
