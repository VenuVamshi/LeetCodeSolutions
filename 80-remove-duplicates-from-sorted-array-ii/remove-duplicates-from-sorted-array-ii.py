class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        write_index = 0  # next position to write a valid element (also = count of kept elements)
        
        for current_value in nums:  # read each element left to right
            # Keep current_value if:
            #   1. fewer than 2 elements written so far, OR
            #   2. the element two slots back is different (so current_value has appeared < 2 times)
            if write_index < 2 or nums[write_index - 2] != current_value:
                nums[write_index] = current_value
                write_index += 1
        
        return write_index  # new length of the deduplicated (max 2x) prefix