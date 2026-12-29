class Solution {
public:
    bool canCross(const vector<int>& stones) { // @5
        int n = int(stones.size()); // @6
        vector<vector<int>> dp(n, vector<int>(n + 2)); // @7
        dp[0][0] = 1; // @8
        unordered_map<int,int> index; // @9
        for (int i = 0; i < n; ++i) { // @10
            index[stones[i]] = i; // @11
        }
        vector<int> queue(n * n); // @13
        int head = 0; // @14
        int tail = 1; // @15
        while (head < tail) { // @16
            int code = queue[head]; // @17
            ++head; // @18
            int i = code / n; // @19
            int last = code % n; // @20
            if (i == n - 1) { // @21
                return true; // @22
            }
            for (int d = max(1, last - 1); d <= last + 1; ++d) { // @24
                int pos = stones[i] + d; // @25
                if (index.count(pos)) { // @26
                    int j = index.at(pos); // @27
                    if (dp[j][d] == 0) { // @28
                        dp[j][d] = 1; // @29
                        queue[tail] = j * n + d; // @30
                        ++tail; // @31
                    }
                }
            }
        }
        return false; // @36
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),2,32);
in.check(a[0]==0,"首项必须为零。"); for(int i=1;i<int(a.size());++i) in.check(a[i]>a[i-1],"严格递增。");
return s.canCross(a);
