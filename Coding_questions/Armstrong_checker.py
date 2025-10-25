def armstrong_checker(n):
    new_str = str(n)
    length = len(new_str)
    return n == sum(int(x) ** length for x in new_str)

print(armstrong_checker(153))





#Checking the changes from the vs code to git 