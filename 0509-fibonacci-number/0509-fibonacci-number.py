# class Solution:
#     def fib(self, n: int) -> int:
#         if(n==0):
#             return 0
#         if (n==1):
#             return 1
#         last = self.fib(n-1)
#         secondLast = self.fib(n-2)
#         ans = last + secondLast
#         return ans


# #  approach 2
# class Solution:
#     def fib(self, n: int) -> int:
#         if n <= 1:
#             return n
#         return self.fib(n - 1) + self.fib(n - 2)



# #  approach 3
# class Solution:
#     def fib(self, n: int) -> int:
#         if n==0 or n==1:
#             return n
#         return self.fib(n-1) + self.fib(n-2)



# approach 4 

class Solution:
    def fib(self, n: int) -> int:
        ans = self.fun(n)
        return ans
        

    def fun(self,n):
        if n==0 or n==1:
            return n
        return self.fun(n-1) + self.fun(n-2)

