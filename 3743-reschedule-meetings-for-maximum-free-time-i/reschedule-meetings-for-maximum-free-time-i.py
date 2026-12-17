from itertools import islice

class Solution:
    def maxFreeTime(
        self, eventTime: int, k: int, startTime: list[int], endTime: list[int]
    ) -> int:
        n = len(startTime)
        if k >= n:
            return eventTime - (sum(endTime) - sum(startTime))

        busy = sum(islice(endTime, k)) - sum(islice(startTime, k))
        best = startTime[k] - busy

        for s_add, e_add, s_rem, e_rem, right in zip(
            islice(startTime, k, n - 1),
            islice(endTime, k, n - 1),
            startTime,
            endTime,
            islice(startTime, k + 1, n),
        ):
            busy += (e_add - s_add) - (e_rem - s_rem)
            free = right - e_rem - busy
            if free > best:
                best = free

        busy += (endTime[-1] - startTime[-1]) - (
            endTime[n - 1 - k] - startTime[n - 1 - k]
        )
        last_free = eventTime - endTime[n - 1 - k] - busy
        return last_free if last_free > best else best