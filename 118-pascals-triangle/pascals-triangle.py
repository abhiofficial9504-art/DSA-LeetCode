class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        ans = [1]
        final_ans = []
        final_ans.append(ans)

        for r in range(numRows-1):
            middle = []
            for i in range(len(ans) - 1):
                value = ans[i] + ans[i+1]
                middle.append(value)

            ans = [1] + middle + [1]
            final_ans.append(ans)

        return final_ans
 
            