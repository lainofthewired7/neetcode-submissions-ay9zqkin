class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        
        l = max(weights)

        r = ret = sum(weights)

        while l <= r:

            mid = (l + r) // 2

            curDays = 1

            cur = 0

            for weight in weights:

                cur += weight

                if cur > mid:

                    curDays+=1

                    cur = weight

            if curDays <= days:

                r = mid-1

                ret = min(ret, mid)

            else:

                l = mid+1

        return ret

        



