class Solution:
    def minimumRightShifts(self, nums: List[int]) -> int:
        arr = nums
        n = len(arr)
        c=0
        l=0
        for j in range(n-1):
            if arr[j] <= arr[j+1]:
                l+=1
        if l == n-1:
            return 0
            
        for k in range(1,n):
            c = 0
            for i in range(k,n+k-1):
                idx = i 
                # print(k,arr[(idx)%n],arr[(idx+1)%n])
                if arr[(idx)%n] >= arr[(idx+1)%n]:
                    break
                else:
                    c  += 1
            print(f"c:{c}")
            print(k)
            if c == n-1:
                return n-k
                break
            
        return -1
                