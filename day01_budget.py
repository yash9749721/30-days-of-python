#monthly budget
name=input("Enter your Name: ")
sal=int(input("Enter your Monthly salary: "))
ef=int(input("Enter your Monthly expense on food: "))
et=int(input("Enter your Monthly expense on travel: "))
em=int(input("Enter your Monthly expenses other than this: "))
te=ef+et+em
balance=sal-te
save=balance/sal *100
print(f"Name :{name}\nYour salary :{sal}\nTotal Expenses :{te}\nBalance remaining :{balance}\nPercentage saved:{save:.2f}")