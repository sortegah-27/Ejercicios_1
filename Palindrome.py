class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0 or (x % 10 == 0 and x != 0):
            return False
        
        reversed_half = 0
        while x > reversed_half:
            reversed_half = reversed_half * 10 + x % 10
            x //= 10
        
        return x == reversed_half or x == reversed_half // 10

x = int(input("Ingresa un número: "))

sol = Solution()
resultado = sol.isPalindrome(x)

if resultado:
    print(f"{x} ES un número palíndromo ✔")
else:
    print(f"{x} NO es un número palíndromo ✘")