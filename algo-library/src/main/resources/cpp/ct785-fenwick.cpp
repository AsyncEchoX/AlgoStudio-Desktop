class Solution {
public:
    string minInteger(string s, int k) { // @5
        int n = int(s.size()); // @6
        vector<deque<int>> pos; // @7
        for (int d = 0; d < 10; ++d) { // @8
            pos.emplace_back(); // @9
        }
        for (int i = 0; i < n; ++i) { // @11
            int d = s[i]-'0'; // @12
            pos[d].push_back(i); // @13
        }
        vector<int> bit(n + 1); // @15
        string out; // @16
        for (int i = 0; i < n; ++i) { // @17
            int d = 0; // @18
            while (d < 10 && (int)out.size() == i) { // @19
                if (!pos[d].empty()) { // @20
                    int p = pos[d].front(); // @21
                    int cost = p; // @22
                    int j = p; // @23
                    while (j > 0) { // @24
                        cost -= bit[j]; // @25
                        j -= j & -j; // @26
                    }
                    if (cost <= k) { // @28
                        k -= cost; // @29
                        out += char(48+d); // @30
                        pos[d].pop_front(); // @31
                        j = p + 1; // @32
                        while (j <= n) { // @33
                            bit[j] += 1; // @34
                            j += j & -j; // @35
                        }
                    }
                }
                d += 1; // @39
            }
        }
        return out; // @42
    }
};
%%
auto t=in.line();
in.check(regex_match(t,regex("[1-9][0-9]{0,23}")),"输入数字串无效。");
return s.minInteger(t,in.range(in.num(),0,1000000000));
