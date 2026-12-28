n = int(input())
print(("12" if n%400 == 0 or (n % 100 != 0 and n % 4 == 0) else "13")+"/09/"+"0"*(4-len(str(n)))+str(n))