class Solution {
public:
    int numTimesAllBlue(vector<int>& flips) { // @5
        int n = int(flips.size()); // @6
        int count = 0; // @7
        int right = 0; // @8
        for (int i = 0; i < n; ++i) { // @9
            right = max(right, flips[i]); // @10
            if (right == i + 1) { // @11
                count += 1; // @12
            }
        }
        return count; // @15
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=32,"数据尺寸无效。");
for(int x:a) in.range(x,1,32);
in.check(set<int>(a.begin(),a.end()).size()==a.size() && *max_element(a.begin(),a.end())<=int(a.size()),"必须为排列。");
return s.numTimesAllBlue(a);
