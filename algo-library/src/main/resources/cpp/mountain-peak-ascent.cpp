class Solution {
public:
    int peakIndexInMountainArray(vector<int>& nums) { // @5
        int pos = 0; // @6
        for (int i = 1; i < int(nums.size()); ++i) { // @7
            if (nums[i] < nums[i - 1]) { // @8
                break; // @9
            }
            pos = i; // @11
        }
        return pos; // @13
    }
};
%%
auto nums = in.ints();
in.check(3 <= int(nums.size()) && int(nums.size()) <= 64, "山脉长度为 3 至 64。"s);
int peakIn = 1;
while (peakIn < int(nums.size()) && nums[peakIn] > nums[peakIn - 1]) {
    peakIn += 1;
}
in.check(1 < peakIn && peakIn < int(nums.size()), "峰点必须位于内部。"s);
while (peakIn < int(nums.size())) {
    in.check(nums[peakIn] < nums[peakIn - 1], "峰后需要严格递减，不能出现平台或第二个峰。"s);
    peakIn += 1;
}
return s.peakIndexInMountainArray(nums);
