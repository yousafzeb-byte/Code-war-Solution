# Solution: Even or Odd
def even_or_odd(number): return "Even" if number % 2 == 0 else "Odd"
    
# Solution: Convert a Number to a String
def number_to_string(num): return str(num)

# Solution: Remove String Spaces
def no_space(x): return x.replace(" ", "")

# OR, if you chose Vowel Count
def get_count(sentence):
    def get_count(sentence):return sum(1 for c in sentence if c in "aeiou")
