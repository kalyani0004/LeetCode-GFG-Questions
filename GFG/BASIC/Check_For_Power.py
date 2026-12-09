class Solution:
    def isPower(self, x, y):
        if x == 1:
            return y == 1

        if x == 0:
            return y == 0

        power = 1

        while power < y:
            power *= x

        return power == y
