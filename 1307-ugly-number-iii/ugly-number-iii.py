'''
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ans = 1
        while(n):
            ans += 1
            if ans%a==0 or ans%b==0 or ans%c==0:
                n -= 1
        
        return ans
'''
#Who writes in c++ x python 🤣😭😭

'''
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = math.lcm(a,b)
        bc = math.lcm(c,b)
        ac = math.lcm(a,c)
        abc = math.lcm(ab,c)

        low = 1
        high = 2*(10**9)
        mid = 0

        while(low<high){
            mid = (low+high)//2
            curr = mid//a + mid//b + mid//c - mid//ab - mid//bc - mid//ac + mid//abc
            if(n<=curr){
                high = curr
            }
            else{
                low = curr+1
            }
        }

        return mid
'''
#think opposite 
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = math.lcm(a,b)
        bc = math.lcm(c,b)
        ac = math.lcm(a,c)
        abc = math.lcm(ab,c)

        low = 1
        high = 2*(10**9)
        mid = 0

        while(low<high):
            mid = (low+high)//2
            curr = mid//a + mid//b + mid//c - mid//ab - mid//bc - mid//ac + mid//abc
            if(n<=curr):
                high = mid

            else:
                low = mid+1

        return low