class Solution {
public:
    int singleNumber(vector<int>& nums) {
        unordered_map<int, int> dictionary;

        for (int i : nums) {
            dictionary[i]++;
        }

        for (auto& [k, v] : dictionary) {
            if (v == 1) {
                return k;
            }
        }

        return -1;
    }
};