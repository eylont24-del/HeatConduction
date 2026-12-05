class Body:
    def __init__(self, mass, c , temp):
        self.mass = mass
        self.c = c
        self.temp = temp

        if mass <= 0:
            raise ValueError('Mass must be above 0')

        if c <= 0:
            raise ValueError(' specific heat must be above 0')

        if temp < 0:
            raise ValueError(' Temperture must 0 or more')


    def add_heat(self, Q):
        del_temp = Q/(self.mass * self.c)
        self.temp += del_temp
        return self.temp

if __name__ == '__main__':
    body1 = Body(100 , 0.15 , 200)

    print(body1.add_heat(20))
    print(body1.add_heat(-40))