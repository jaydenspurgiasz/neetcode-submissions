"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end



Sol:
Lets just iterate greedily, always tracking the room that ends the fastest
If a room done, we just schedukle with that room next
If no rooms done, we have to add another
Use a min heap(priority queue) to track rooms in time order
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key=lambda intv: intv.start)
        rooms = 0
        pq = []

        for intv in intervals:
            if rooms > 0 and intv.start >= pq[0]:
                heapq.heappop(pq)
            else:
                rooms += 1
            heapq.heappush(pq, intv.end)

        return rooms


