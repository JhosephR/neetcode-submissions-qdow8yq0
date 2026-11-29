class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        def numSubArrays(largestSum):
            subArrL, sumL, sumArrL = 1, 0, []
            for i, n in enumerate(nums):
                sumL += n
                if sumL > largestSum:
                    sumArrL.append(sumL - n)
                    sumL = n
                    subArrL += 1
            sumArrL.append(sumL)

            subArrR, sumR, sumArrR = 1, 0, []
            for i, n in enumerate(reversed(nums)):
                sumR += n
                if sumR > largestSum:
                    sumArrR.append(sumR - n)
                    sumR = n
                    subArrR += 1
            sumArrR.append(sumR)

            print(sumArrL, subArrL, sumArrR, subArrR)

            return min(max(sumArrL), max(sumArrR)), max(subArrL, subArrR)
        
        l, r = max(nums), sum(nums)
        ans = r
        if k == 1:
            return ans

        while l <= r:
            m = l + (r - l) // 2
            minimizedSum, numSubArr = numSubArrays(m)
            if numSubArr <= k:
                ans = min(ans,minimizedSum)
                r = m - 1
            else:
                l = m + 1
        return ans