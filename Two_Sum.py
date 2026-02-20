class Solution:
    def twoSum(self, nums: list, target: int) -> list:
        # Usamos un diccionario para guardar número → índice
        visto = {}
        
        for i, num in enumerate(nums):
            complemento = target - num
            
            if complemento in visto:
                return [visto[complemento], i]
            
            visto[num] = i

# Pedir datos al usuario
print("=== Two Sum ===\n")

n = int(input("¿Cuántos elementos tiene el arreglo? "))
nums = []
for i in range(n):
    num = int(input(f"  Elemento {i+1}: "))
    nums.append(num)

target = int(input("\nIngresa el target: "))

# Resolver
sol = Solution()
resultado = sol.twoSum(nums, target)

print(f"\nArreglo: {nums}")
print(f"Target:  {target}")
print(f"Índices: {resultado}  → nums[{resultado[0]}] + nums[{resultado[1]}] = {nums[resultado[0]]} + {nums[resultado[1]]} = {target} ✔")
