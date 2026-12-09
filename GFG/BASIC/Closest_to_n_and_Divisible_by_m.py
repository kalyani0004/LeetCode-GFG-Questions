class Solution:
    def closestNumber(self, n: int, m: int) -> int:
        # code here
        lower=(n//m)*m
        upper=lower+m
        if abs(n-lower)>abs(n-upper):
            return upper
        elif abs(n-upper)>abs(n-lower):
            return lower
        else:
            return lower if abs(upper)<abs(lower) else upper 
