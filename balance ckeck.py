file = open("poducts.txt", "r")

for line in file:

    try:
        data = line.strip().split(",")

        name = data[0]
        balance= int(data[1])
        print("Name :", name)
        print("Balance :",balance)
        print("-----------------------------")

    except:
        print("Invalid record :",line.strip().split(","))

file.close()