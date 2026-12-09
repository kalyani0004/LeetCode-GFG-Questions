class Solution:
    def findMedian(self, arr):
        #code here.
        a=sorted(arr)
        if len(a)%2!=0:
            return a[len(a)//2]
        else:
            median=(a[len(a)//2]+a[len(a)//2-1])/2
            return median
