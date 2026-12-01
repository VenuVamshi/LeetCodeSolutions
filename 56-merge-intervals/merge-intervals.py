class Solution:
    def merge(self, intervals):

        # Sort intervals by starting coordinate.
        intervals.sort(key=lambda interval: interval[0])

        # Copy the first interval into the result.
        ans = [intervals[0][:]]

        # Process each remaining interval exactly once.
        for i in range(1, len(intervals)):

            currentStart, currentEnd = intervals[i]

            # Access the last merged interval.
            lastEnd = ans[-1][1]

            # Check whether the current interval overlaps.
            if currentStart <= lastEnd:

                # Extend the last merged interval.
                ans[-1][1] = max(lastEnd, currentEnd)

            else:
                # Start a new disjoint interval.
                ans.append([currentStart, currentEnd])

        return ans