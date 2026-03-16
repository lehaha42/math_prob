
def main():
    c = 1
    for i in range(3):
        c *= float(input(f"шанс отказа {i+1} станка: "))
    print(f"шанс отказа всех станков - {c}")


if __name__ == '__main__':
    main()
