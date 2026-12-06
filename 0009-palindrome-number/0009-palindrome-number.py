class Solution:
    def isPalindrome(self, x: int) -> bool:
        reverse = 0
        num = x
        while num >0:
            ld = num%10
            reverse = reverse*10 + ld
            num = num//10
        return reverse == x

        
        