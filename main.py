
class Kitob:
    def __init__(self, nomi, muallif, sahifa_soni):
        self.nomi = nomi
        self.muallif = muallif
        self.sahifa_soni = sahifa_soni

    def info(self):
        print(self.nomi, self.muallif, self.sahifa_soni)


kitob1 = Kitob("O‘tkan kunlar", "Abdulla Qodiriy", 300)
kitob2 = Kitob("Alkimyogar", "Paulo Coelho", 200)



class Talaba:
    def __init__(self, ism, yosh, kurs):
        self.ism = ism
        self.yosh = yosh
        self.kurs = kurs

    def info(self):
        print(self.ism, self.yosh, self.kurs)


talaba1 = Talaba("Ali", 20, 2)
talaba2 = Talaba("Vali", 22, 3)



class Telefon:
    def __init__(self, model, rang, narx):
        self.model = model
        self.rang = rang
        self.narx = narx

    def info(self):
        print(self.model, self.rang, self.narx)


tel1 = Telefon("iPhone 13", "qora", 1200)
tel2 = Telefon("Samsung S21", "oq", 900)



class Mashina:
    def __init__(self, marka, rang, yil):
        self.marka = marka
        self.rang = rang
        self.yil = yil

    def info(self):
        print(self.marka, self.rang, self.yil)


m1 = Mashina("Cobalt", "oq", 2022)
m2 = Mashina("Malibu", "qora", 2023)



class Xodim:
    def __init__(self, ism, lavozim, maosh):
        self.ism = ism
        self.lavozim = lavozim
        self.maosh = maosh

    def info(self):
        print(self.ism, self.lavozim, self.maosh)


x1 = Xodim("Ali", "Dasturchi", 1000)
x2 = Xodim("Vali", "Manager", 1500)



if __name__ == "__main__":
    kitob1.info()
    talaba1.info()
    tel1.info()
    m1.info()
    x1.info()
