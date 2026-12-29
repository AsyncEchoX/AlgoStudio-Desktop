class Solution {
public:
    vector<string> findLadders(string beginWord, string endWord, vector<string>& wordList) { // @5
        int n = int(wordList.size()) + 1; // @6
        vector<string> words(n); // @7
        words[0] = beginWord; // @8
        for (int i = 1; i < n; ++i) { // @9
            words[i] = wordList[i - 1]; // @10
        }
        int width = int(beginWord.size()); // @12
        vector<vector<int>> near(n, vector<int>(n)); // @13
        for (int i = 0; i < n; ++i) { // @14
            for (int j = i + 1; j < n; ++j) { // @15
                int diff = 0; // @16
                for (int k = 0; k < width; ++k) { // @17
                    if (words[i][k] != words[j][k]) { // @18
                        diff += 1; // @19
                    }
                }
                if (diff == 1) { // @22
                    near[i][j] = 1; // @23
                    near[j][i] = 1; // @24
                }
            }
        }
        vector<string> out; // @28
        vector<int> parent(n); // @29
        fill(parent.begin(), parent.end(), -1); // @30
        parent[0] = 0; // @31
        deque<int> q; // @32
        q.push_back(0); // @33
        while (!q.empty()) { // @34
            int u = q.front(); q.pop_front(); // @35
            if (words[u] == endWord) { // @36
                while (u != 0) { // @37
                    out.push_back(words[u]); // @38
                    u = parent[u]; // @39
                }
                out.push_back(beginWord); // @41
                reverse(out.begin(), out.end()); // @42
                return out; // @43
            }
            for (int v = 1; v < n; ++v) { // @45
                if (near[u][v] == 1 && parent[v] == -1) { // @46
                    parent[v] = u; // @47
                    q.push_back(v); // @48
                }
            }
        }
        return out; // @52
    }
};
%%
auto a=in.line(), b=in.line();auto w=in.words();
in.check(regex_match(a,regex("[a-z]{1,8}")) && regex_match(b,regex("[a-z]{1,8}")) && a.size()==b.size() && w.size()<=12,"词长或词典规模无效。");
for(auto& x:w)in.check(x.size()==a.size() && regex_match(x,regex("[a-z]+")),"词典中必须是等长小写词。");
return s.findLadders(a,b,w);
