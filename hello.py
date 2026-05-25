a = int(input("Nhập canh a :"))
b = int(input("Nhập canh b :"))
c = int(input("Nhập canh c :"))

if a + b < c and a + c > b and b + c > a :
    print("Không phải tâm giác")
elif a == b or a == c or b == c :
    print("Tam giac deu")
elif a*a + b*b == c*c :
    print("Tam giac vuong")
elif a == b == c :
    print("Tam giac can")
else :
    print("Tam giac binh thuong")