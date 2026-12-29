class Solution {
public:
    int numPairsDivisibleBy60(vector<int>& time) { // @5
        int n = int(time.size()); // @6
        vector<int> freq(60); // @7
        int ans = 0; // @8
        for (int i = 0; i < n; ++i) { // @9
            int r = time[i] % 60; // @10
            freq[r] += 1; // @11
        }
        for (int i = 0; i < 2; ++i) { // @13
            int r = i * 30; // @14
            int count = freq[r]; // @15
            int pairs = count * (count - 1) / 2; // @16
            ans += pairs; // @17
        }
        for (int r = 1; r < 30; ++r) { // @19
            int pairs = freq[r] * freq[60 - r]; // @20
            ans += pairs; // @21
        }
        return ans; // @23
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=120,"数据尺寸无效。");
for(int x:a) in.range(x,1,500);
return s.numPairsDivisibleBy60(a);
