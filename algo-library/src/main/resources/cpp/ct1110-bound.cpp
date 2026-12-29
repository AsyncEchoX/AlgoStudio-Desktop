class Solution {
public:
    int kSimilarity(string s, string target) { // @5
        int n = int(s.size()); // @6
        int best = n - 1; // @7
        vector<string> stack; // @8
        vector<int> depth; // @9
        stack.push_back(s); // @10
        depth.push_back(0); // @11
        while (!stack.empty()) { // @12
            string cur = stack.back(); stack.pop_back(); // @13
            int steps = depth.back(); depth.pop_back(); // @14
            int wrong = 0; // @15
            int i = n; // @16
            for (int k = 0; k < n; ++k) { // @17
                if (cur[k] != target[k]) { // @18
                    wrong += 1; // @19
                    i = min(i, k); // @20
                }
            }
            if (wrong == 0) { // @23
                best = min(best, steps); // @24
            }
            if (steps + (wrong + 1) / 2 < best) { // @26
                for (int j = i + 1; j < n; ++j) { // @27
                    if (cur[j] == target[i] && cur[j] != target[j]) { // @28
                        string a = cur; // @29
                        a[i] = cur[j]; // @30
                        a[j] = cur[i]; // @31
                        string next = a; // @32
                        stack.push_back(next); // @33
                        depth.push_back(steps + 1); // @34
                    }
                }
            }
        }
        return best; // @39
    }
};
%%
auto a=in.line(),b=in.line();
auto x=a,y=b;sort(x.begin(),x.end());sort(y.begin(),y.end());in.check(regex_match(a,regex("[a-f]{1,8}"))&&x==y,"两个字符串必须是合法变位词。");
return s.kSimilarity(a,b);
