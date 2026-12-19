class Solution:
    def isPalindrome(self, s: str) -> bool:
        if (len(s)<=1):
            return True
        
        s = "".join(i for i in s if i.isalnum() == True).lower()
        

        return self.helper(s,0,len(s)-1)
        

    def helper(self,s,start,end):
        if (start > end):
            return True
        if(s[start] != s[end]):
            return False
        return self.helper(s, start+1, end-1)