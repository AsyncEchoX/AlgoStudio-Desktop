class Solution {
public:
    vector<int> findErrorNums(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> freq(n + 1); // @7
        for (int x : nums) { // @8
            freq[x] += 1; // @9
        }
        int dup = 0; // @11
        int miss = 0; // @12
        for (int x = 1; x < n + 1; ++x) { // @13
            if (freq[x] == 2) { // @14
                dup = x; // @15
            }
            if (freq[x] == 0) { // @17
                miss = x; // @18
            }
        }
        return {dup, miss}; // @21
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=2 && int(a.size())<=48,"数据尺寸无效。");
for(int x:a) in.range(x,1,48);
set<int> seen;for(int x:a)seen.insert(in.range(x,1,int(a.size())));in.check(seen.size()+1==a.size(),"需要恰好一个重复值。");
return s.findErrorNums(a);
