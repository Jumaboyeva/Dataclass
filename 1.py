class Moshina:
    def __init__(self, madel, rang, tezlik, yil):
        self.madel = madel
        self.rang = rang
        self.tezlik = tezlik
        self.yil = yil


gentra = Moshina ("Gentra 1.6", "oq","200", "2025" )


damas = Moshina ("damas 2", "oq", "140", "2024")


bmw = Moshina ("bmw m5", "qora", "300", "2026")

print(f"Madel: {gentra.madel}")
print(F"rang: {gentra.rang}")
print(f"tezlik: {gentra.tezlik}")
print(f"yil: {gentra.yil}")

print("-"*30)

print(f"Madel: {damas.madel}")
print(F"rang: {damas.rang}")
print(f"tezlik: {damas.tezlik}")
print(f"yil: {damas.yil}")

print("-"*30)

print(f"Madel: {bmw.madel}")
print(F"rang: {bmw.rang}")
print(f"tezlik: {bmw.tezlik}")
print(f"yil: {bmw.yil}")

talaba = Talaba ()