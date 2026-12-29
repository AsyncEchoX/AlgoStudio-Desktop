class Solution {
public:
    int numTimesAllBlue(vector<int>& flips) { // @5
        int n = int(flips.size()); // @6
        int count = 0; // @7
        vector<int> on(n + 1); // @8
        int gap = 1; // @9
        for (int i = 0; i < n; ++i) { // @10
            on[flips[i]] = 1; // @11
            while (gap <= n && on[gap] == 1) { // @12
                gap += 1; // @13
            }
            if (gap - 1 == i + 1) { // @15
                count += 1; // @16
            }
        }
        return count; // @19
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=32,"数据尺寸无效。");
for(int x:a) in.range(x,1,32);
in.check(set<int>(a.begin(),a.end()).size()==a.size() && *max_element(a.begin(),a.end())<=int(a.size()),"必须为排列。");
return s.numTimesAllBlue(a);
