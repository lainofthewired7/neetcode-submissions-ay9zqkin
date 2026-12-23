"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:

        starts = []

        ends = []

        for interval in intervals:

            starts.append(interval.start)

            ends.append(interval.end)

        starts.sort()

        ends.sort()

        ret = 0

        maxx = 0

        startPtr = 0

        endPtr = 0

        while startPtr < len(ends):

            if starts[startPtr] < ends[endPtr]:

                ret += 1

                startPtr += 1

                maxx = max(maxx, ret)

            else:

                ret -= 1

                endPtr+=1

        return maxx





