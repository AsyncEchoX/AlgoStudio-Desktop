class Solution {
public:
    int numPairsDivisibleBy60(vector<int>& time) { // @5
        int n = int(time.size()); // @6
        vector<int> freq(60); // @7
        int ans = 0; // @8
        for (int i = 0; i < n; ++i) { // @9
            int r = time[i] % 60; // @10
            int need = (60 - r) % 60; // @11
            ans += freq[need]; // @12
            freq[r] += 1; // @13
        }
        return ans; // @15
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=120,"数据尺寸无效。");
for(int x:a) in.range(x,1,500);
return s.numPairsDivisibleBy60(a);
