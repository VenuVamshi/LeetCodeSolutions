class Solution:
    def compress(self, chars: list[str]) -> int:
        #init 
        n, r, w = len(chars), 0, 0
        #loop till r exhausts
        while r < n:
            # remember curChar and start
            curChar,start = chars[r],r
            # identify complete seq count
            while r < n and chars[r] == curChar: r += 1
            count = r - start
            #write group 
            chars[w] = curChar
            w += 1
            #write count if only greate than 1
            if count > 1:
                for digit in str(count):
                    chars[w] = digit
                    w += 1
        
        return w