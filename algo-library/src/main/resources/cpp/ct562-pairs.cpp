class Solution {
public:
    void wiggleSort(vector<int>& nums) { // @5
        sort(nums.begin(), nums.end()); // @6
        int n = int(nums.size()); // @7
        for (int i = 1; i + 1 < n; i += 2) { // @8
            int temp = nums[i]; // @9
            nums[i] = nums[i + 1]; // @10
            nums[i + 1] = temp; // @11
        }
        return; // @13
    }
};
%%
auto a=in.ints();
in.range(int(a.size()),1,60);
s.wiggleSort(a);
return a;
