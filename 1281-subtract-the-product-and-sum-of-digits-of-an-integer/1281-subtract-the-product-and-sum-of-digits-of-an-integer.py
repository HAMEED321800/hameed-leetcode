class Solution:
    def subtractProductAndSum(self, n: int) -> int:

        digits = str(n)

        product = 1
        total = 0

        for digit in digits:
            num = int(digit)
            product *= num
            total += num

        return product - total
        