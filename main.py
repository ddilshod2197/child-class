class Avto:
    def __init__(self, rang, model, yil):
        self.rang = rang
        self.model = model
        self.yil = yil

class AvtoMarka(Avto):
    def __init__(self, rang, model, yil, marka):
        super().__init__(rang, model, yil)
        self.marka = marka

class AvtoModel(AvtoMarka):
    def __init__(self, rang, model, yil, marka, dvigatel):
        super().__init__(rang, model, yil, marka)
        self.dvigatel = dvigatel

class AvtoTaymer(AvtoModel):
    def __init__(self, rang, model, yil, marka, dvigatel, korobka):
        super().__init__(rang, model, yil, marka, dvigatel)
        self.korobka = korobka

avto = AvtoTaymer("qora", "Lada", 2020, "Lada", "1.6", "avtomat")
print(avto.rang)
print(avto.model)
print(avto.yil)
print(avto.marka)
print(avto.dvigatel)
print(avto.korobka)
```

```python
class Avto:
    def __init__(self, rang, model, yil):
        self.rang = rang
        self.model = model
        self.yil = yil

class AvtoMarka(Avto):
    def __init__(self, rang, model, yil, marka):
        super().__init__(rang, model, yil)
        self.marka = marka

class AvtoModel(AvtoMarka):
    def __init__(self, rang, model, yil, marka, dvigatel):
        super().__init__(rang, model, yil, marka)
        self.dvigatel = dvigatel

class AvtoTaymer(AvtoModel):
    def __init__(self, rang, model, yil, marka, dvigatel, korobka):
        super().__init__(rang, model, yil, marka, dvigatel)
        self.korobka = korobka

class AvtoKuzov(AvtoTaymer):
    def __init__(self, rang, model, yil, marka, dvigatel, korobka, kuzov):
        super().__init__(rang, model, yil, marka, dvigatel, korobka)
        self.kuzov = kuzov

avto = AvtoKuzov("qora", "Lada", 2020, "Lada", "1.6", "avtomat", "sedan")
print(avto.rang)
print(avto.model)
print(avto.yil)
print(avto.marka)
print(avto.dvigatel)
print(avto.korobka)
print(avto.kuzov)
```

```python
class Avto:
    def __init__(self, rang, model, yil):
        self.rang = rang
        self.model = model
        self.yil = yil

class AvtoMarka(Avto):
    def __init__(self, rang, model, yil, marka):
        super().__init__(rang, model, yil)
        self.marka = marka

class AvtoModel(AvtoMarka):
    def __init__(self, rang, model, yil, marka, dvigatel):
        super().__init__(rang, model, yil, marka)
        self.dvigatel = dvigatel

class AvtoTaymer(AvtoModel):
    def __init__(self, rang, model, yil, marka, dvigatel, korobka):
        super().__init__(rang, model, yil, marka, dvigatel)
        self.korobka = korobka

class AvtoRang(AvtoTaymer):
    def __init__(self, rang, model, yil, marka, dvigatel, korobka, rang):
        super().__init__(rang, model, yil, marka, dvigatel, korobka)
        self.rang = rang

avto = AvtoRang("qora", "Lada", 2020, "Lada", "1.6", "avtomat", "qora")
print(avto.rang)
print(avto.model)
print(avto.yil)
print(avto.marka)
print(avto.dvigatel)
print(avto.korobka)
print(avto.rang)
```

```python
class Avto:
    def __init__(self, rang, model, yil):
        self.rang = rang
        self.model = model
        self.yil = yil

class AvtoMarka(Avto):
    def __init__(self, rang, model, yil, marka):
        super().__init__(rang, model, yil)
        self.marka = marka

class AvtoModel(AvtoMarka):
    def __init__(self, rang, model, yil, marka, dvigatel):
        super().__init__(rang, model, yil, marka)
        self.dvigatel = dvigatel

class AvtoTaymer(AvtoModel):
    def __init__(self, rang, model, yil, marka, dvigatel, korobka):
        super().__init__(rang, model, yil, marka, dvigatel)
        self.korobka = korobka

class AvtoKorobka(AvtoTaymer):
    def __init__(self, rang, model, yil, marka, dvigatel, korobka, korobka_turi):
        super().__init__(rang, model, yil, marka, dvigatel, korobka)
        self.korobka_turi = korobka_turi

avto = AvtoKorobka("qora", "Lada", 2020, "Lada", "1.6", "avtomat", "mekanika")
print(avto.rang)
print(avto.model)
print(avto.yil)
print(avto.marka)
print(avto.dvigatel)
print(avto.korobka)
print(avto.korobka_turi)
```

```python
class Avto:
    def __init__(self, rang, model, yil):
        self.rang = rang
        self.model = model
        self.yil = yil

class AvtoMarka(Avto):
    def __init__(self, rang, model, yil, marka):
        super().__init__(rang, model, yil)
        self.marka = marka

class AvtoModel(AvtoMarka):
    def __init__(self, rang, model, yil, marka, dvigatel):
        super().__init__(rang, model, yil, marka)
        self.dvigatel = dvigatel

class AvtoTaymer(AvtoModel):
    def __init__(self, rang, model, yil, marka, dvigatel, korobka):
        super().__init__(rang, model, yil, marka, dvigatel)
        self.korobka = korobka

class AvtoKuzov(AvtoTaymer):
    def __init__(self, rang, model, yil, marka, dvigatel, korobka, kuzov):
        super().__init__(rang, model, yil, marka, dvigatel, korobka)
        self.kuzov = kuzov

class AvtoRang(AvtoKuzov):
    def __init__(self, rang, model, yil, marka, dvigatel, korobka, kuzov, rang):
        super().__init__(rang, model, yil, marka, dvigatel, korobka, kuzov)
        self.rang = rang

avto = AvtoRang("qora", "Lada", 2020, "Lada", "1.6", "avtomat", "sedan", "qora")
print(avto.rang)
print(avto.model)
print(avto.yil)
print(avto.marka)
print(avto.dvigatel)
print(avto.korobka)
print(avto.kuzov)
print(avto.rang)
```

```python
class Avto:
    def __init__(self, rang, model, yil):
        self.rang = rang
        self.model = model
        self.yil = yil

class AvtoMarka(Avto):
    def __init__(self, rang, model, yil, marka):
        super().__init__(rang, model, yil)
        self.marka = marka

class AvtoModel(AvtoMarka):
    def __init__(self, rang, model, yil, marka, dvigatel):
        super().__init__(rang, model, yil, marka)
        self.dvigatel = dvigatel

class AvtoTaymer(AvtoModel):
    def __init__(self, rang, model, yil, marka, dvigatel, korobka):
        super().__init__(rang, model, yil, mark
