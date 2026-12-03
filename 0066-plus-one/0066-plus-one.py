class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        if digits[-1] != 9:
            digits[-1] += 1
        else:
            pos = 0
            for i in range(2,len(digits)+1):
                if digits[-i] != 9:
                    digits[-i] += 1                
                    pos = -i
                    break

            if pos == 0:
                digits.insert(0,1)
                pos = -len(digits)
            
            i = pos+1
            while i < 0:
                digits[i] = 0
                i+=1

        return digits