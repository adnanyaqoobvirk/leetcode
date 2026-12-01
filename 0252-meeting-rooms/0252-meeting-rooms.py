class Solution:
    def canAttendMeetings(self, intervals: list[list[int]]) -> bool:
        intervals.sort(key=lambda x: x[1])
        pend = -1
        for start, end in intervals:
            if start < pend:
                return False
            pend = end
        return True