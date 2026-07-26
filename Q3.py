'''Q03 Palindrome Check
Write a function is_palindrome(s) that returns True if the string reads the same forwards and
backwards,
ignoring
spaces
and
capitalisation,
and
False
otherwise.
Examples:
is_palindrome("racecar") -> True is_palindrome("A man a plan a canal Panama") -> True
is_palindrome("hello") -> False
■ Hint: Strip out spaces and lowercase the string, then compare it to its reverse (s[::-1]).
'''
def is_palindrome(s):
    clean = s.replace(" ", "")
    if clean == clean[::-1]:
        return True
    else:
        return False


print(is_palindrome("racecar"))