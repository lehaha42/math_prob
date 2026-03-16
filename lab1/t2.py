
def main():
    a = list(map(float, input("1 отрезок: ").split(',')))
    b = list(map(float, input("2 отрезок: ").split(',')))
    c = max(a[1], b[1]) - min(a[0], b[0])
    d = min(a[1], b[1]) - max(a[0], b[0])
    print(f"шанс - {d/c if d/c > 0 else 0}")


if __name__ == '__main__':
    main()
