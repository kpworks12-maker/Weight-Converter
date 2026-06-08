#weight converter

weight = float(input("Enter weight : "))
unit = input("Enter unit(kg or lbs): ")

if unit == "kg":
    weight = weight * 2.205
    unit = "pounds"
elif unit == "lb":
    weight = weight / 2.205
    unit = "kilos"
else:
    print (f" {unit} is invalid")

print(f" your weight is {round(weight)} {unit}")