class MySolution:
    def __init__(self):
        self.flag = False  # optional, you don't have to use this
    
    def binarySearch(self, nums, target, left=None, right=None):
        """
        Recursive binary search implementation.
        
        Args:
            nums: Sorted array of numbers in ascending order
            target: Number to search for
            left: Left boundary index (optional, defaults to 0)
            right: Right boundary index (optional, defaults to len(nums) - 1)
        
        Returns:
            bool: True if target is found in nums, False otherwise
        """
        # Initialize left and right on first call
        if left is None:
            left = 0
        if right is None:
            right = len(nums) - 1
        
        # Base case: element not found
        if left > right:
            return False
        
        # Calculate middle index
        mid = (left + right) // 2
        
        # Base case: element found
        if nums[mid] == target:
            return True
        
        # Recursive case: search left half
        if nums[mid] > target:
            return self.binarySearch(nums, target, left, mid - 1)
        
        # Recursive case: search right half
        return self.binarySearch(nums, target, mid + 1, right)


# Example usage
if __name__ == "__main__":
    student_solution = MySolution()
    
    # Test case 1
    result1 = student_solution.binarySearch([1, 2, 3, 4, 5], 3)
    print(f"binarySearch([1, 2, 3, 4, 5], 3) = {result1}")  # Expected: True
    
    # Test case 2
    result2 = student_solution.binarySearch([1, 2, 3, 4, 5], 8)
    print(f"binarySearch([1, 2, 3, 4, 5], 8) = {result2}")  # Expected: False
    
    # Test case 3
    result3 = student_solution.binarySearch([1, 2, 3, 4, 5], 1)
    print(f"binarySearch([1, 2, 3, 4, 5], 1) = {result3}")  # Expected: True
    
    # Test case 4
    result4 = student_solution.binarySearch([1, 2, 3, 4, 5], 5)
    print(f"binarySearch([1, 2, 3, 4, 5], 5) = {result4}")  # Expected: True
