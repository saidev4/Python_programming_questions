Character = "Madam"
Character = Character.lower()
new_character = ""
for char in Character:
    new_character = char + new_character 
    
if Character == new_character:
    print(f'{Character} is a palindrome')
else:
    print(f'{Character} is not a palindrome')
        