#1
def qoshish2 (a,b,c):
    return a+b+c
son=int(input("1-sonni kriting: "))
son2=int(input("2-sonni kriting: "))
son3=int(input("3-sonni kriting: "))
print(qoshish2(son,son2,son3))
#2
def reverse_text(text: str) -> str:
    return text [::-1]
matn = "salom dunyo"
print(reverse_text (matn))
#3
def son(sonlar):
    return max(sonlar)
sonlar = [1,4,3,6,7,5,8]
print(son(sonlar))
#4
def about(ism,familiya,yosh):
    print(f"Mening ismim {ism} mining familiyam {familiya} mening yoshim {yosh}")
    

print(about("Nurmuhammad", "Rahmatov", 14))
    

#5
def is_even(n: int) -> bool:
    return n % 2 == 0