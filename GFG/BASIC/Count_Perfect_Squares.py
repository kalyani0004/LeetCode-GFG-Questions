class Solution:
    def countSquares(self, n):
        # code here 
        counts=0
        for i in range(1,n):
            sqr=i*i
            if sqr<n:
                counts+=1
            else:
                break
        return counts
