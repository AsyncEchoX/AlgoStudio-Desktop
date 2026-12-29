class Solution {
public:
    int smallestDistancePair(vector<int>& nums, int k) { // @5
        int n = int(nums.size()); // @6
        sort(nums.begin(),nums.end()); // @7
        int low = 0; // @8
        int high = nums[n - 1] - nums[0]; // @9
        while (low < high) { // @10
            int mid = (low + high) / 2; // @11
            int left = 0; // @12
            int count = 0; // @13
            for (int right = 0; right < n; ++right) { // @14
                while (nums[right] - nums[left] > mid) { // @15
                    left += 1; // @16
                }
                count += right - left; // @18
            }
            if (count >= k) { // @20
                high = mid; // @21
            }
            else { // @23
                low = mid + 1; // @24
            }
        }
        return low; // @27
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=2 && int(a.size())<=16,"数据尺寸无效。");
for(int x:a) in.range(x,0,1000000);
int k=in.range(in.num(),1,120);
in.check(2 * k <= int(a.size()) * (int(a.size()) - 1),"数对数量不足。");
return s.smallestDistancePair(a,k);
