class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        unordered_map<int, int> complements;
        for (int i = 0; i < nums.size(); i++)
        {
            int curr_num = target - nums[i];
            if (complements.find(curr_num) != complements.end())
            {
                return {complements[curr_num], i};
            }
            complements.insert({nums[i], i});
        }

        return {};
    }
};
