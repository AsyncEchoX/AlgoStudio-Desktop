class Solution {
public:
    int findLength(const vector<int>& first, const vector<int>& second) { // @5
        const auto& a = first.size() <= second.size() ? first : second; // @6
        const auto& b = &a == &first ? second : first; // @7
        if (int(a.size()) == 0) { // @8
            return 0; // @9
        }
        int cap = 2 * int(a.size()) + 1; // @11
        vector<array<int,101>> go(cap, array<int,101>{}); // @12
        vector<int> len(cap), link(cap); // @13
        int size = 1, last = 0; // @14
        link[0] = -1; // @15
        for (int x : a) { // @16
            int cur = size++; // @17
            len[cur] = len[last] + 1; // @18
            int p = last; // @19
            while (p >= 0 && go[p][x] == 0) { // @20
                go[p][x] = cur; // @21
                p = link[p]; // @22
            }
            if (p < 0) { // @24
                link[cur] = 0; // @25
            } else { // @26
                int q = go[p][x]; // @27
                if (len[p] + 1 == len[q]) { // @28
                    link[cur] = q; // @29
                } else { // @30
                    int clone = size++; // @31
                    go[clone] = go[q]; // @32
                    len[clone] = len[p] + 1; // @33
                    link[clone] = link[q]; // @34
                    while (p >= 0 && go[p][x] == q) { // @35
                        go[p][x] = clone; // @36
                        p = link[p]; // @37
                    }
                    link[q] = clone; // @39
                    link[cur] = clone; // @40
                }
            }
            last = cur; // @43
        }
        int v = 0, length = 0, best = 0; // @45
        for (int x : b) { // @46
            while (v != 0 && go[v][x] == 0) { // @47
                v = link[v]; // @48
                length = len[v]; // @49
            }
            if (go[v][x] != 0) { // @51
                v = go[v][x]; // @52
                length++; // @53
            }
            best = max(best, length); // @55
        }
        return best; // @57
    }
};
%%
auto a=in.ints(), b=in.ints();
for(const auto& x:{a,b}){in.check(x.size()<=64,"每行最多 64 项");for(int v:x)in.range(v,0,100);}
return s.findLength(a,b);
