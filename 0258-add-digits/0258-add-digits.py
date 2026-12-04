class Solution:
    def addDigits(self, num: int) -> int:
        temp=num
        
        while temp>=10:
            result=0

            while temp>0:
                digit=temp%10
                result+=digit
                temp=temp//10
            temp=result

        return temp