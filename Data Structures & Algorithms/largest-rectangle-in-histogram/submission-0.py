class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:

        '''
        Intution - we pass through the rectnages and keep storing their index and heights
        When we come across a height which is lesser then one at hand we pop it - but when doing so we record its area
        More importantly when we remove it we know the height in hand can be extended back so we keep a tarck of star index as well.
        Once done we have some rectnagles left in stack - for that we do a next pass to calculate their areas
        '''

        stack = [] # index,height pair (Index is the start index from where a rectangle can be drawn)
        maxArea = 0
        for i,h in enumerate(heights):
            start = i # Initita the start index assuming the rectangles can be drawn from this index itself

            while stack and stack[-1][1]>h: # we encounter a lesser height rectange
                index,height = stack.pop()
                maxArea = max(maxArea, height*(i-index))
                start = index #We update the start to the back from where the rectangle was removed
            stack.append([start,h])
            # print(maxArea)
            # print(stack)
        
        ## Now calculating max area for whats left

        for s in stack:
            maxArea = max(maxArea,s[1]*(len(heights)-s[0]))
        
        return maxArea
        