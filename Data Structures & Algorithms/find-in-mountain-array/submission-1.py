class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        l, r = 1, mountainArr.length() - 2
        while l <= r:
            m = l + (r - l) // 2
            left, mid, right = mountainArr.get(m - 1), mountainArr.get(m), mountainArr.get(m + 1)
            if mid < right:
                l = m + 1
            elif left > mid:
                r = m - 1
            else:
                break

        l, r = 0, m
        while l <= r:
            m = l + (r - l) // 2
            mid = mountainArr.get(m)
            if mid < target:
                l = m + 1
            elif mid > target:
                r = m - 1
            else:
                return m
        
        l, r = m + 1, mountainArr.length() - 1
        while l <= r:
            m = l + (r - l) // 2
            mid = mountainArr.get(m)
            if mid > target:
                l = m + 1
            elif mid < target:
                r = m - 1
            else:
                return m
        return -1