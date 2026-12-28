class Solution {
public:
    static constexpr long long MOD = 1000000007LL; // @5
    static constexpr long long BASE = 131; // @6
    int findLength(vector<int>& a, vector<int>& b) { // @7
        int m = int(a.size()), n = int(b.size()); // @8
        int best = 0; // @9
        vector<long long> pa(m + 1); // @10
        vector<long long> pb(n + 1); // @11
        vector<long long> power(min(m, n) + 1); // @12
        power[0] = 1; // @13
        for (int i = 0; i < m; i++) { // @14
            pa[i + 1] = (pa[i] * BASE + a[i]) % MOD; // @15
        }
        for (int i = 0; i < n; i++) { // @17
            pb[i + 1] = (pb[i] * BASE + b[i]) % MOD; // @18
        }
        for (int i = 1; i < int(power.size()); i++) { // @20
            power[i] = power[i - 1] * BASE % MOD; // @21
        }
        int lo = 1, hi = min(m, n); // @23
        while (lo <= hi) { // @24
            int k = lo + (hi - lo) / 2; // @25
            unordered_map<long long, vector<int>> positions; // @26
            for (int i = 0; i + k <= m; i++) { // @27
                long long key = (pa[i + k] - pa[i] * power[k] % MOD + MOD) % MOD; // @28
                positions[key].push_back(i); // @29
            }
            bool found = false; // @31
            for (int j = 0; j + k <= n && !found; j++) { // @32
                long long key = (pb[j + k] - pb[j] * power[k] % MOD + MOD) % MOD; // @33
                if (!positions.contains(key)) { // @34
                    continue; // @35
                }
                for (int i : positions[key]) { // @37
                    int z = 0; // @38
                    while (z < k && a[i + z] == b[j + z]) { // @39
                        z++; // @40
                    }
                    if (z == k) { // @42
                        found = true; // @43
                        break; // @44
                    }
                }
            }
            if (found) { // @48
                best = k; // @49
                lo = k + 1; // @50
            } else { // @51
                hi = k - 1; // @52
            }
        }
        return best; // @55
    }
};
%%
auto a=in.ints(), b=in.ints();
for(const auto& x:{a,b}){in.check(x.size()<=64,"每行最多 64 项");for(int v:x)in.range(v,0,100);}
return s.findLength(a,b);
