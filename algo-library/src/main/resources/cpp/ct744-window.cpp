class Solution {
public:
    vector<int> shortestSeq(const vector<int>& big, const vector<int>& small) { // @5
        int n = int(big.size()); // @6
        int m = int(small.size()); // @7
        int start = -1; // @8
        int best = n + 1; // @9
        unordered_map<int, int> count; // @10
        for (int x : small) { // @11
            count[x] = 0; // @12
        }
        int left = 0; // @14
        int covered = 0; // @15
        for (int r = 0; r < n; ++r) { // @16
            int x = big[r]; // @17
            if (count.count(x)) { // @18
                if (count[x] == 0) { // @19
                    ++covered; // @20
                }
                ++count[x]; // @22
            }
            while (covered == m) { // @24
                if (r - left + 1 < best) { // @25
                    start = left; // @26
                    best = r - left + 1; // @27
                }
                int y = big[left]; // @29
                if (count.count(y)) { // @30
                    --count[y]; // @31
                    if (count[y] == 0) { // @32
                        --covered; // @33
                    }
                }
                ++left; // @36
            }
        }
        if (start < 0) { // @39
            return {}; // @40
        }
        return {start, start + best - 1}; // @42
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,60);
auto b=in.ints(); in.range(int(b.size()),1,12);
in.check(set<int>(b.begin(),b.end()).size()==b.size(),"目标必须互异。");
return s.shortestSeq(a, b);
