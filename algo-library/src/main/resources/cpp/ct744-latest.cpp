class Solution {
public:
    vector<int> shortestSeq(const vector<int>& big, const vector<int>& small) { // @5
        int n = int(big.size()); // @6
        int m = int(small.size()); // @7
        int start = -1; // @8
        int best = n + 1; // @9
        vector<int> last(m); // @10
        fill(last.begin(), last.end(), -1); // @11
        for (int r = 0; r < n; ++r) { // @12
            int left = r; // @13
            for (int j = 0; j < m; ++j) { // @14
                if (big[r] == small[j]) { // @15
                    last[j] = r; // @16
                }
                left = min(left, last[j]); // @18
            }
            if (left >= 0) { // @20
                if (r - left + 1 < best) { // @21
                    start = left; // @22
                    best = r - left + 1; // @23
                }
            }
        }
        if (start < 0) { // @27
            return {}; // @28
        }
        return {start, start + best - 1}; // @30
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,60);
auto b=in.ints(); in.range(int(b.size()),1,12);
in.check(set<int>(b.begin(),b.end()).size()==b.size(),"目标必须互异。");
return s.shortestSeq(a, b);
