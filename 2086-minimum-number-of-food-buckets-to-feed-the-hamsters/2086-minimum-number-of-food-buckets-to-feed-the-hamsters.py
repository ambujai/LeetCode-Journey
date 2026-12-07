class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        
        result = 0
        hamsters = list(hamsters)

        if len(hamsters)==1:
            if hamsters[0]=="H":
                return -1
            elif hamsters[0]==".":
                return 0
                


        if hamsters[0] == "H" and hamsters[1] == "H":
            return -1
        elif hamsters[0] == "H" and hamsters[1] == ".":
            result += 1
            hamsters[1]="B"
        
        if hamsters[-1] == "H" and hamsters[-2] == "H":
            return -1
        elif hamsters[-1] == "H" and hamsters[-2] == ".":
            if hamsters[-2] != "B":
                result += 1
                hamsters[-2]="B"
        
        for i in range(1,len(hamsters)-1):
            if hamsters[i] == 'H':
                if hamsters[i-1] == "B" or hamsters[i+1] == "B":
                    continue
                if hamsters[i-1] == 'H' and hamsters[i+1] == 'H':
                    return -1
                elif hamsters[i+1] == '.':
                    result += 1
                    hamsters[i+1]="B"
                elif hamsters[i-1] == '.':
                    result += 1
                    hamsters[i-1]="B"
        return result
