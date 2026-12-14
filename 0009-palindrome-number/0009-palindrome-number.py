class Solution:
    def isPalindrome(self, x: int) -> bool:
        reverse = 0
        num = x
        while num >0:
            ld = num%10
            reverse = reverse*10 + ld
            num = num//10
        return reverse == x

        
#  another approach -->

class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False

        reverse = 0
        xcopy = x

        while x > 0:
            reverse = (reverse * 10) + (x % 10)
            x //= 10
        
        return reverse == xcopy