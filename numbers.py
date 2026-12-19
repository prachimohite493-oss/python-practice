import math

my_num = -5
print(pow(3, 6)) # 3 ki power 6
print(str(my_num)) # string bana deta hai
print(abs(my_num)) # negative sign hata deta hai
print(max(3, 6)) # bada number deta hai
print(min(2, 5)) # chota number deta hai
print(round(2.7)) # nearest integer deta hai
print("floor(3.8) =", math.floor(3.8)) # neeche wala integer 
print("ceil(3.8) =", math.ceil(3.8)) # upar wala integer
print("sqrt(38) =", math.sqrt(38)) # 38 ka squareroot dega 
print("trunc(2.4) =", math.trunc(2.4)) # decimal ko hata deta hai


#--------Extra math function-----------#
print("factorial(6) =", math.factorial(6))
print("gcd(2, 6) =", math.gcd(2, 6))
print("lcm(7, 10) =", math.lcm(7, 10))
print("pi=", math.pi)


#--------built-in extras--------------#
print("sum([1, 2, 3]) =", sum([1, 2, 3]))  # 6
print("divmod(17, 5) =", divmod(17, 5))    # (3, 2) yaani quotient 3, remainder 2


#-----------operators----------------#
print("10 + 2 =", 10 + 2)
print("10 - 2 =", 10 - 2)
print("10 * 2 =", 10 * 2)
print("10 / 2 =", 10 / 2)
print("10 // 2 =", 10 // 2)
print("10 % 2 =", 10 % 2)