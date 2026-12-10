class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        '''arr=[]
        arr=nums1+nums2
        arr.sort()
        n=len(arr)
        if n%2==1:
            return float(arr[n//2])
        else:
            return float((arr[n//2-1]+arr[n//2])/2)'''
        if len(nums1)>len(nums2):
            nums1,nums2=nums2,nums1

        m=len(nums1)
        n=len(nums2)

        low=0
        high=m

        while low<=high:
            i=(low+high)//2
            j=(m+n+1)//2-i

            left1=float('-inf') if i==0 else nums1[i-1]
            right1=float('inf') if i==m else nums1[i]

            left2=float('-inf') if j==0 else nums2[j-1]
            right2=float('inf') if j==n else nums2[j]

            if left1<=right2 and left2<=right1:

                if (m+n)%2==1:
                    return float(max(left1,left2))
                else:
                    return (max(left1,left2)+min(right1,right2))/2

            elif left1>right2:
                high=i-1

            else:
                low=i+1