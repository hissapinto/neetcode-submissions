class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n

        memory = [None] * (n + 1)
        memory[1] = 1
        memory[2] = 2

        def recClibimStairs(x: int) -> int:
            if memory[x]:
                return memory[x]
            
            memory[x - 1] = recClibimStairs(x - 1)
            memory[x - 2] = recClibimStairs(x - 2)
            return  memory[x - 1] + memory[x - 2]

        return recClibimStairs(n)