Text = input("Enter the elements of the array separated by space: ").split()
result = ""
for i in Text:
    if i.lower not in "aeiou":
        result += i
print(result)



