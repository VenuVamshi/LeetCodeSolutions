class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        #init count var,prefix_sum list,prefix_sum_freq dictionary
        cnt, ps, psf = 0, 0, {0:1}
        #traverse list
        for num in nums:
            #update ps
            ps += num
            #Count earlier prefixes that form a sum of k.
            req_sum = ps - k
            cnt += psf.get(req_sum,0)
           # Record the current prefix sum.
            psf[ps] = psf.get(ps,0) + 1
        #return count
        return cnt
