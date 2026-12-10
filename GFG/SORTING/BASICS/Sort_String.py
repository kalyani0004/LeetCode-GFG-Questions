class Solution:
    def sortString(self, s: str) -> str:
        # code here
        arr=list(s)
        arr.sort()
        s1="".join(arr)
        return s1
