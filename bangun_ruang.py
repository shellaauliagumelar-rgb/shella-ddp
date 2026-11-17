import math

# luas permukaan kubus
def kubus(sisi):
    return 6 * sisi **2

#luas permukaan balok
def balok(panjang, lebar, tinggi):
    return 2 * (panjang * lebar + panjang * tinggi + lebar * tinggi)

# luas permukaan bola
def bola(jari_jari):
    return 4 * math.pi * jari_jari ** 2

#luas permukaan tabung
def tabung(jari_jari, tinggi):
    return 2 * math.pi * jari_jari * (jari_jari + tinggi)