class Solution {
public:
    bool containsNearbyAlmostDuplicate(vector<int>& nums, int k, int t) { // @5
        int n = int(nums.size()); // @6
        long long width = t + 1LL; // @7
        unordered_map<long long, long long> box; // @8
        for (int i = 0; i < n; ++i) { // @9
            long long x = nums[i] + 2147483648LL; // @10
            long long id = x / width; // @11
            for (int d = -1; d < 2; ++d) { // @12
                long long key = id + d; // @13
                if (box.count(key)) { // @14
                    long long diff = abs(x - box.at(key)); // @15
                    if (diff <= t) { // @16
                        return true; // @17
                    }
                }
            }
            box[id] = x; // @21
            if (i >= k) { // @22
                long long gone = (nums[i - k] + 2147483648LL) / width; // @23
                box.erase(gone); // @24
            }
        }
        return false; // @27
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=40,"数据尺寸无效。");
for(int x:a) in.range(x,-2147483648,2147483647);
int k=in.range(in.num(),0,2147483647);
int t=in.range(in.num(),0,2147483647);
return s.containsNearbyAlmostDuplicate(a,k,t);
