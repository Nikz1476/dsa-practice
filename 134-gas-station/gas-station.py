class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        n=len(gas)
        tank = 0
        start = 0
        for i in range(n):

            diff = gas[i] - cost[i]
            tank += diff

            if tank < 0:
                start = i+1
                tank = 0
        if sum(gas) - sum(cost)<0:
            return -1
        
        return start