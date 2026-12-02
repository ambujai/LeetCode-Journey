class Solution {
public:
    int searchInsert(vector<int>& nums, int target) {
        for (int i : nums) {
            if (i == target || i > target) {
                return find(nums.begin(), nums.end(), i) - nums.begin();
            }
        }
        return nums.size();
    }
};