class Solution:
    # Solves in O(n^2) which is inefficient for large input sizes
    # def maxArea(self, height: list[int]) -> int:
    #     max_area = 0
        
    #     for outer in range(len(height)):
    #         for inner in range(outer + 1, len(height)):
    #             w = inner - outer
    #             h = min(height[outer], height[inner])
    #             area = w * h
    #             max_area = max(max_area, area)
        
    #     return max_area
    
    # This solution uses the two pointer technique
    def maxArea(self, height: list[int]) -> int:
        left = 0
        right = len(height) - 1
        max_area = 0

        while left < right:
            width = right - left
            h = min(height[left], height[right])
            area = width * h
            max_area = max(max_area, area)

            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

        return max_area
    

if __name__ == "__main__":
    soln = Solution()
    
    height = [ 1, 8, 6, 2, 5, 4, 8, 3, 7 ]
    print(soln.maxArea(height))
    
    height = [8,7,2,1]
    print(soln.maxArea(height))