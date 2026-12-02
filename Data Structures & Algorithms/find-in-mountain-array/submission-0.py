class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        def binarySearch_l(l, r):
            while l <= r:
                m = l + (r - l) // 2
                n = mountainArr.get(m)
                if n < target:
                    l = m + 1
                elif n > target:
                    r = m - 1
                else:
                    return m
            return -1

        def binarySearch_r(l, r):
            while l <= r:
                m = l + (r - l) // 2
                n = mountainArr.get(m)
                if n < target:
                    r = m - 1
                elif n > target:
                    l = m + 1
                else:
                    return m
            return -1

        l, r = 1, mountainArr.length() - 2
        ans = -1
        # Find peak
        while l <= r:
            m = l + (r - l) // 2
            n = mountainArr.get(m)
            print(n)

            if mountainArr.get(m - 1) > n:  # peak is on the left
                r = m - 1
            elif n < mountainArr.get(m + 1): # peak is on the right
                l = m + 1
            else:
                if n == target:
                    return m

                left = binarySearch_l(0, m - 1)    # search left side
                if left != -1:
                    return left

                right = binarySearch_r(m + 1, mountainArr.length() - 1)     # search right side
                if right != -1:
                    return right
                break
        return -1