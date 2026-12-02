class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        ans = [1]

        for r in range(rowIndex):
            middle = []

            for i in range(len(ans) - 1):
                value = ans[i] + ans[i+1]
                middle.append(value)
            
            ans = [1] + middle + [1]

        return ans