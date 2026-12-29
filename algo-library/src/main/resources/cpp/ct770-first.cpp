class Solution {
public:
    int longestWPI(vector<int>& hours) { // @5
        int n = int(hours.size()); // @6
        int best = 0; // @7
        unordered_map<int,int> first; // @8
        int sum = 0; // @9
        for (int i = 0; i < n; ++i) { // @10
            int score = hours[i] > 8 ? 1 : -1; // @11
            sum += score; // @12
            if (sum > 0) { // @13
                best = i + 1; // @14
            }
            else { // @16
                if (first.contains(sum-1)) { // @17
                    best = max(best,i+1-first[sum-1]); // @18
                }
            }
            if (!first.contains(sum)) { // @21
                first[sum]=i+1; // @22
            }
        }
        return best; // @25
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=36,"数据尺寸无效。");
for(int x:a) in.range(x,0,24);
return s.longestWPI(a);
