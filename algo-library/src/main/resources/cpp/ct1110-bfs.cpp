class Solution {
public:
    int kSimilarity(string s, string target) { // @5
        int n = int(s.size()); // @6
        deque<string> q; // @7
        unordered_set<string> seen; // @8
        seen.insert(s); // @9
        q.push_back(s); // @10
        int steps = 0; // @11
        while (!q.empty()) { // @12
            int size = int(q.size()); // @13
            for (int k = 0; k < size; ++k) { // @14
                string cur = q.front(); q.pop_front(); // @15
                if (cur == target) { // @16
                    return steps; // @17
                }
                int i = 0; // @19
                while (cur[i] == target[i]) { // @20
                    i += 1; // @21
                }
                for (int j = i + 1; j < n; ++j) { // @23
                    if (cur[j] == target[i] && cur[j] != target[j]) { // @24
                        string a = cur; // @25
                        a[i] = cur[j]; // @26
                        a[j] = cur[i]; // @27
                        string next = a; // @28
                        if (!seen.count(next)) { // @29
                            seen.insert(next); // @30
                            q.push_back(next); // @31
                        }
                    }
                }
            }
            steps += 1; // @36
        }
        return -1; // @38
    }
};
%%
auto a=in.line(),b=in.line();
auto x=a,y=b;sort(x.begin(),x.end());sort(y.begin(),y.end());in.check(regex_match(a,regex("[a-f]{1,8}"))&&x==y,"两个字符串必须是合法变位词。");
return s.kSimilarity(a,b);
