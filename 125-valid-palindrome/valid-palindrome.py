class Solution(object):
    def isPalindrome(self, s):
        rev_p = ""
        for i in s :
            if i.isalnum():
                rev_p += i.lower()
        return rev_p == rev_p[::-1]         
        
        