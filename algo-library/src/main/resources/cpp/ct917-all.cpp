class Solution {
public:
    vector<vector<int>> minimumAbsDifference(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        long long best = 4294967296LL; // @7
        vector<vector<int>> out; // @8
        for (int i = 0; i < n; ++i) { // @9
            for (int j = i + 1; j < n; ++j) { // @10
                int lo = min(nums[i], nums[j]); // @11
                int hi = max(nums[i], nums[j]); // @12
                long long gap = (long long) hi - lo; // @13
                if (gap < best) { // @14
                    best = gap; // @15
                    out.clear(); // @16
                }
                if (gap == best) { // @18
                    out.push_back({lo, hi}); // @19
                }
            }
        }
        sort(out.begin(), out.end()); // @23
        return out; // @24
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=2 && int(a.size())<=36,"数据尺寸无效。");
for(int x:a) in.range(x,-2147483648,2147483647);
in.check(set<int>(a.begin(),a.end()).size()==a.size(),"输入必须互异。");
return s.minimumAbsDifference(a);
