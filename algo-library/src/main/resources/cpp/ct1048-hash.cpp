class Solution {
public:
    int longestSubsequence(const vector<int>& arr, int difference) { // @5
        int n = int(arr.size()); // @6
        unordered_map<int, int> dp; // @7
        int best = 0; // @8
        for (int i = 0; i < n; ++i) { // @9
            int x = arr[i]; // @10
            int prev = x - difference; // @11
            int size = (dp.count(prev) ? dp.at(prev) : 0) + 1; // @12
            dp[x] = size; // @13
            best = max(best, size); // @14
        }
        return best; // @16
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,100);
for(int z:a) in.range(z,-10000,10000);
int b=in.range(in.num(),-10000,10000);
return s.longestSubsequence(a, b);
