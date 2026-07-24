file = open("poducts.txt", "r")

name = input("Enter Account Holder Name : ").lower()

found = False

for line in file:

    try:
        data = line.strip().split(",")

        holder = data[0].lower()
        balance = float(data[1])

    except:
        continue

    if holder == name:

        interest = balance * 2 / 100

        print("Account Holder :", data[0])
        print("Current Balance :", balance)
        print("This Month Interest :", interest)

        found = True
        break

if not found:
    print("Account Holder Not Found")

file.close()