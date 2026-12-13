class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        '''first=-1
        last=-1

        for i in range(len(nums)):
            if nums[i]==target:
                if first==-1:
                    first=i
                last=i
        return [first,last]'''
        '''l=0
        r=len(nums)-1
        while l<=r:
            m=(l+r)//2
            if nums[m]==target:
                first=m
                last=m
                while first>0 and nums[first-1]==target:
                    first-=1
                while last<len(nums)-1 and nums[last+1]==target:
                    last+=1
                return [first,last]
            elif nums[m]<target:
                l=m+1
            else:
                r=m-1
        return [-1,-1]'''
        def fp():
            l=0
            r=len(nums)-1
            ans=-1

            while l<=r:
                m=(l+r)//2

                if nums[m]==target:
                    ans=m
                    r=m-1
                elif nums[m]<target:
                    l=m+1
                else:
                    r=m-1
                
            return ans
        def lp():
            l=0
            r=len(nums)-1
            ans=-1

            while l<=r:
                m=(l+r)//2

                if nums[m]==target:
                    ans=m
                    l=m+1
                elif nums[m]<target:
                    l=m+1
                else:
                    r=m-1
                
            return ans
        return [fp(),lp()]

                