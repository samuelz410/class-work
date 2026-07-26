'''Q02 Count Vowels
Write a function count_vowels(s) that takes a string and returns the number of vowels (a, e, i, o, u)
it contains. The function should be case-insensitive. Examples: count_vowels("Hello World") -> 3
count_vowels("PYTHON") -> 1 count_vowels("gym") -> 0
■ Hint: Convert to lowercase first, then check if each character is in the vowel set.'''

def count_vowels(s):
          vowel ="eioua"
          count = 0
          for char in (s):
            if char in vowel:
             count +=1
             print(f"number of vowel: {count}")
            
                 

w = input("enter a  word")
count_vowels(w)