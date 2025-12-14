from TempConverter import TempConverter
c = float(input("Enter Your c: "))
obj = TempConverter(c)
f = obj.to_fahrenheit()
print(f)