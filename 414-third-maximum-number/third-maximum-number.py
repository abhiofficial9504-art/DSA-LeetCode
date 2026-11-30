class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        maxi = None
        sec_maxi = None
        third_maxi = None

        for num in nums:
            if num == maxi or num == sec_maxi or num == third_maxi:
                continue
                
            if maxi is None or num > maxi:
                third_maxi = sec_maxi
                sec_maxi = maxi
                maxi = num

            elif sec_maxi is None or num > sec_maxi:
                third_maxi = sec_maxi
                sec_maxi = num
            
            elif third_maxi is None or num > third_maxi:
                third_maxi = num

        if third_maxi is None:
            return maxi

        return third_maxi