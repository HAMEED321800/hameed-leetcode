class Solution:
    def peakIndexInMountainArray(self, arr: List[int]) -> int:
        original_start = 0
        while True:
            size = len(arr)
            mid = size // 2
            mid_before = mid-1
            mid_after = mid+1
            if arr[mid] > arr[mid_before] and arr[mid] > arr[mid_after]:
                return original_start + mid
            if arr[mid] < arr[mid_before]:
                arr = arr[:mid+1]
            else:
                arr = arr[mid-1:]
                original_start += mid-1
       