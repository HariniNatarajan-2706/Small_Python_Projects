a=int(input("Enter 1 to check number palindrom and 2 to check string palindrom:"))
c=0
match a:
    case 1:
        c=1
        num=int(input("Enter a number to be checked:"))
        strnum=str(num)
        temp=strnum
        if(temp==strnum[::-1]):
            print("palindrome")
        else:
            print("not a palindrome")
    case 2:
        c=1
        string=input("Enter a String to be checked:")
        temp=string
        if(temp==string[::-1]):
            print("palindrome")
        else:
            print("not a palindrome")
if(c==0):
    print("Give valid input")