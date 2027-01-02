class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        count = [0, 0, 0]
        for i in bills :
            if i == 5 :
                count[0] += 1
            elif i == 10 :
                if count[0] >= 1 :
                    count[0] -= 1
                    count[1] += 1
                else :
                    return False
            elif i == 20 :
                if count[0] >= 1 and count[1] >= 1 :
                    count[0] -= 1
                    count[1] -= 1
                    count[2] += 1
                elif count[0] >= 3 :
                    count[0] -= 3
                    count[2] += 1
                else :
                    return False
        return True