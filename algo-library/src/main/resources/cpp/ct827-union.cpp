class Solution {
public:
    bool equationsPossible(vector<string>& equations) { // @5
        int n = int(equations.size()); // @6
        vector<int> parent(26); // @7
        for (int i = 0; i < 26; ++i) { // @8
            parent[i] = i; // @9
        }
        for (int phase = 0; phase < 2; ++phase) { // @11
            for (int i = 0; i < n; ++i) { // @12
                string e = equations[i]; // @13
                bool equal = e[1] == '='; // @14
                if (equal == (phase == 0)) { // @15
                    int a = e[0] - 'a'; // @16
                    int b = e[3] - 'a'; // @17
                    while (parent[a] != a) { // @18
                        a = parent[a]; // @19
                    }
                    while (parent[b] != b) { // @21
                        b = parent[b]; // @22
                    }
                    if (equal) { // @24
                        parent[a] = b; // @25
                    }
                    else { // @27
                        if (a == b) { // @28
                            return false; // @29
                        }
                    }
                }
            }
        }
        return true; // @35
    }
};
%%
auto a=in.words();
in.check(int(a.size()) >= 1 && int(a.size()) <= 18,"约束条数无效。");
for(auto& s0:a)in.check(regex_match(s0,regex("[a-z][!=]=[a-z]")),"约束格式不正确。");
return s.equationsPossible(a);
