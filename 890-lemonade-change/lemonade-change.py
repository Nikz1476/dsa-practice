class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:
        n=len(bills)
        fives,tens,twenty=0,0,0
        for i in range(n):
            if bills[i]==5:
                fives+=1
            elif bills[i]==10:
                if fives>0:
                    tens+=1
                    fives-=1
                else:
                    return False
            else:
                if tens>0 and fives>0:
                    tens-=1
                    fives-=1
                    twenty+=1
                elif fives>=3:
                    fives-=3
                    twenty+=1
                else:
                    return False
        return True
                
