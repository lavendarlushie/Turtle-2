def c_rec(l,b):
    return 2*(l+b)

def c_cir(r):
    return 2*3.14*r

def c_con(r):
    return 2*3.14*r

def c_sph(r):
    return 2*3.14*r

print("1. Circumference of Rectangle")
print("2. Circumference of Circle")
print("3. Circumference of Cone")
print("4. Circumference of Sphere")
option=int(input("Choose on option"))


if option==1:
    l=int(input("Enter length of rectangle"))
    b=int(input("Enter breadth of rectangle"))
    print("The circumference of Rectangle is :",c_rec(l+b))
elif option==2:
    radius=int(input("Enter radius of circle"))
    print("The circumference of Circle is :",c_cir(radius))
elif option==3:
    radius=int(input("Enter radius of cone"))
    print("The circumference of Cone is :",c_con(radius))
elif option==4:
    radius=int(input("Enter radius of sphere"))
    print("The circumference of Circle is :",c_sph(radius))