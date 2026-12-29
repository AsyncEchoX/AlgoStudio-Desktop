class Solution {
public:
    int peakIndexInMountainArray(vector<int>& nums) { // @5
        int low = 1; // @6
        int high = int(nums.size()) - 2; // @7
        while (low < high) { // @8
            int mid = (low + high) / 2; // @9
            if (nums[mid] < nums[mid + 1]) { // @10
                low = mid + 1; // @11
            } else { // @12
                high = mid; // @13
            }
        }
        return low; // @16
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
