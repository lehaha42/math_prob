class Distr:
    def __init__(self, x: list, p: list) -> None:
        assert len(x) == len(p)
        assert abs(1-sum(p)) < 0.1, sum(p)
        self.x, self.p = x, p

    def __str__(self) -> str:
        l = 1+max(*map(lambda a: len(str(a)), self.x), *map(lambda a: len(str(a)), self.p))
        return '|'.join(map(lambda a: str(a)+' '*(l-len(str(a))), self.x))+'\n'+'|'.join(map(lambda a: str(a)+' '*(l-len(str(a))), self.p))

    def M(self) -> float:
        return sum(map(lambda a, b: a*b, self.x, self.p))

    def D(self):
        return sum(map(lambda a, b: a*a*b, self.x, self.p))-self.M()**2


if __name__ == '__main__':
    n = 5
    p = 0.4
    d = Distr([i+1 for i in range(n)], [p*(1-p)**i for i in range(n)])
    print(d)
    print(f'M(x) = {d.M()}')
    print(f'D(x) = {d.D()}')
