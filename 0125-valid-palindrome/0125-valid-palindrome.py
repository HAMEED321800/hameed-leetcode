class Solution:
    def isPalindrome(self, s: str) -> bool:
        str_check = ""
        for i in s:
            if i.isalnum():
                str_check += i.lower()
        rev_str = str_check[::-1]

        if str_check == "":
            return True
        elif str_check == rev_str:
            return True
        else:
            return False