#1
def is_prime(number):
    
    if number == 1:
        return False
    
    
    if number == 2:
        return True

    
    if number % 2 == 0:
        return False

    
    for i in range(3, int(number ** 0.5) + 1, 2):
        if number % i == 0:
            return False

    return True

print(is_prime(5))   
print(is_prime(10))  
print(is_prime(15))  
print(is_prime(20))

#2

def find_palindromes(word_list):
    palindromes = []
    for word in word_list:
        
        lower_word = word.lower()
       
        if lower_word == lower_word[::-1]:
            palindromes.append(word)
    return palindromes

kelimeler = ["Kayak", "elma", "Ada", "Araba", "level", "Kabak"]
print(find_palindromes(kelimeler))

#3

def fibonacci(n):
    
    if n == 0:
        return []
    elif n == 1:
        return [0]

    
    fib_list = [0, 1]

    
    for i in range(2, n):
        next_num = fib_list[-1] + fib_list[-2]
        fib_list.append(next_num)

    return fib_list
print(fibonacci(0))  
print(fibonacci(1))  
print(fibonacci(5))  
print(fibonacci(10)) 

#4

def intersection(list1, list2):
    
    if not list1 or not list2:
        return []

    
    result = list(set(list1) & set(list2))
    return result

print(intersection([1, 2, 3, 4], [3, 4, 5, 6]))     
print(intersection(["elma", "armut"], ["armut", "muz"]))  
print(intersection([], [1, 2, 3]))                  
print(intersection([1, 1, 2], [1, 2, 2]))         

#5

def cache_results(func):
    cache = {}  

    def wrapper(*args):
        
        if args in cache:
            
            return cache[args]
        
        result = func(*args)
        
        cache[args] = result
        return result

    return wrapper

@cache_results
def slow_square(n):
    print(f"{n} sayısı hesaplanıyor...")
    return n * n

print(slow_square(5))  
  
print(slow_square(6))

#6

def calculate(operation, *args):
    if not args:  
        return None

    if operation == "sum":
        return sum(args)
    elif operation == "product":
        result = 1
        for num in args:
            result *= num
        return result
    elif operation == "average":
        return sum(args) / len(args)
    elif operation == "max":
        return max(args)
    elif operation == "min":
        return min(args)
    else:
        
        return None
    
print(calculate("sum", 1, 2, 3, 4))       
print(calculate("product", 2, 3, 4))      
print(calculate("average", 10, 20, 30))   
print(calculate("max", 4, 9, 2))          
print(calculate("min", 4, 9, 2))          
print(calculate("!", 1, 2, 3))

#7

import re
from collections import Counter

def analyze_text(text):
    #
    if not text or text.strip() == "":
        return {
            "char_count": 0,
            "word_count": 0,
            "sentence_count": 0,
            "most_common_word": None,
            "average_word_length": 0.0
        }

    
    char_count = len(text)

    
    sentence_count = len(re.findall(r'[.!?]', text))

    
    words = re.findall(r'\b[a-zA-ZğüşöçıİĞÜŞÖÇ]+\b', text.lower())

    
    word_count = len(words)

    
    if word_count == 0:
        return {
            "char_count": char_count,
            "word_count": 0,
            "sentence_count": sentence_count,
            "most_common_word": None,
            "average_word_length": 0.0
        }

    
    most_common_word = Counter(words).most_common(1)[0][0]

    
    average_word_length = sum(len(w) for w in words) / word_count

    
    return {
        "char_count": char_count,
        "word_count": word_count,
        "sentence_count": sentence_count,
        "most_common_word": most_common_word,
        "average_word_length": average_word_length
    }
  
metin = "Yazılımla uğraşmak çok zevkli değil mi?"
print(analyze_text(metin))

#8

class BankaHesabi:
    def __init__(self, hesap_sahibi):
        self.hesap_sahibi = hesap_sahibi
        self.bakiye = 0.0  

    def para_yatir(self, miktar):
        if miktar <= 0:
            print("Yatırılacak miktar pozitif olmalıdır.")
            return
        self.bakiye += miktar
        print(f"{miktar} TL yatırıldı. Güncel bakiye: {self.bakiye} TL")

    def para_cek(self, miktar):
        if miktar <= 0:
            print("Çekilecek miktar pozitif olmalıdır.")
            return
        if miktar > self.bakiye:
            print("Yetersiz bakiye! İşlem gerçekleştirilemedi.")
        else:
            self.bakiye -= miktar
            print(f"{miktar} TL çekildi. Güncel bakiye: {self.bakiye} TL")

    def bakiye_goster(self):
        print(f"Mevcut bakiye: {self.bakiye} TL")
        

hesap = BankaHesabi("Bekir Can Kolaç")

hesap.bakiye_goster()      
hesap.para_yatir(500)      
hesap.para_cek(200)        
hesap.para_cek(400)        
hesap.para_yatir(-50)  

#9

class Ogrenci:
    def __init__(self, ad, soyad):
        self.ad = ad
        self.soyad = soyad
        self.notlar = []  

    def not_ekle(self, not_degeri):
        if 0 <= not_degeri <= 100:
            self.notlar.append(not_degeri)
            print(f"{not_degeri} notu eklendi.")
        else:
            print("Not 0 ile 100 arasında olmalıdır!")

    def ortalama_hesapla(self):
        if not self.notlar:
            print("Henüz not girilmedi.")
            return 0.0
        ortalama = sum(self.notlar) / len(self.notlar)
        return ortalama

    def harf_notu(self):
        ort = self.ortalama_hesapla()
        if ort >= 90:
            return "AA"
        elif ort >= 80:
            return "BA"
        elif ort >= 70:
            return "BB"
        elif ort >= 60:
            return "CB"
        elif ort >= 50:
            return "CC"
        else:
            return "FF" 

ogr1 = Ogrenci("Bekir Can", "Kolaç")

ogr1.not_ekle(85)
ogr1.not_ekle(92)
ogr1.not_ekle(78)

print("Ortalama:", ogr1.ortalama_hesapla())  
print("Harf Notu:", ogr1.harf_notu())   

#10

class Kitap:
    def __init__(self, baslik, yazar, isbn):
        self.baslik = baslik
        self.yazar = yazar
        self.isbn = isbn

    def __str__(self):
        return f"'{self.baslik}' by {self.yazar} (ISBN: {self.isbn})"


class Kutuphane:
    def __init__(self):
        self.kitaplar = []  

    def kitap_ekle(self, kitap):
        self.kitaplar.append(kitap)
        print(f"'{kitap.baslik}' kütüphaneye eklendi.")

    def kitap_ara(self, baslik):
        for kitap in self.kitaplar:
            if kitap.baslik.lower() == baslik.lower():
                return kitap
        return None

    def kitap_odunc_ver(self, baslik):
        kitap = self.kitap_ara(baslik)
        if kitap:
            self.kitaplar.remove(kitap)
            print(f"'{baslik}' ödünç verildi.")
        else:
            print(f"'{baslik}' kütüphanede bulunamadı.")

    def mevcut_kitaplari_goster(self):
        if not self.kitaplar:
            print("Kütüphanede hiç kitap yok.")
        else:
            print(" Mevcut Kitaplar:")
            for kitap in self.kitaplar:
                print(" -", kitap)  
kitap1 = Kitap("1984", "George Orwell", "123456")
kitap2 = Kitap("Hayvan Çiftliği", "George Orwell", "789012")
kitap3 = Kitap("Kürk Mantolu Madonna", "Sabahattin Ali", "345678")

kutuphane = Kutuphane()

kutuphane.kitap_ekle(kitap1)
kutuphane.kitap_ekle(kitap2)
kutuphane.kitap_ekle(kitap3)

kutuphane.mevcut_kitaplari_goster()

bulunan = kutuphane.kitap_ara("1984")
print("\nArama Sonucu:", bulunan)

kutuphane.kitap_odunc_ver("1984")

kutuphane.mevcut_kitaplari_goster()



               