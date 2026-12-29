class Solution {
public:
    int profitableSchemes(int n, int minProfit, const vector<int>& group, const vector<int>& profit) { // @5
        int mod = 1000000007; // @6
        int m = int(group.size()); // @7
        map<int, int> freq; // @8
        for (int i = 0; i < m; ++i) { // @9
            int key = group[i] * 101 + profit[i]; // @10
            ++freq[key]; // @11
        }
        vector<vector<long long>> ways(n + 1, vector<long long>(minProfit + 1)); // @13
        ways[0][0] = 1; // @14
        for (const auto& [key, amount] : freq) { // @15
            int count = freq.at(key); // @16
            int cost = key / 101; // @17
            int gain = key % 101; // @18
            vector<long long> choose(count + 1); // @19
            choose[0] = 1; // @20
            for (int i = 1; i <= count; ++i) { // @21
                for (int k = i; k > 0; --k) { // @22
                    choose[k] = (choose[k] + choose[k - 1]) % mod; // @23
                }
            }
            vector<vector<long long>> next(n + 1, vector<long long>(minProfit + 1)); // @26
            for (int k = 0; k <= count; ++k) { // @27
                int people = k * cost; // @28
                for (int u = 0; u <= n - people; ++u) { // @29
                    for (int p = 0; p <= minProfit; ++p) { // @30
                        int earned = min(minProfit, p + k * gain); // @31
                        next[u + people][earned] = (next[u + people][earned] + ways[u][p] * choose[k]) % mod; // @32
                    }
                }
            }
            ways = next; // @36
        }
        long long total = 0; // @38
        for (int u = 0; u <= n; ++u) { // @39
            total = (total + ways[u][minProfit]) % mod; // @40
        }
        return int(total); // @42
    }
};
%%
int a=in.range(in.num(),1,100);
int b=in.range(in.num(),0,50);
auto c=in.ints(); in.range(int(c.size()),1,40);
for(int z:c) in.range(z,1,100);
auto d=in.ints(); in.range(int(d.size()),1,40);
for(int z:d) in.range(z,0,100);
in.check(c.size()==d.size(),"项目人数和利润应一一对应。");
return s.profitableSchemes(a, b, c, d);
