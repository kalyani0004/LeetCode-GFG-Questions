class Solution:
    def quadraticRoots(self, a, b, c):
        # code here
        D=b*b-4*a*c
        if D<0:
            return [-1]
        root1=(-b+math.sqrt(D))/(2*a)
        root2=(-b-math.sqrt(D))/(2*a)
        r1=math.floor(root1)
        r2=math.floor(root2)
        return sorted([r1,r2],reverse=True)
