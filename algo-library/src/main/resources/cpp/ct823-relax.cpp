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
        vector<int> dist(n); // @29
        for (int i = 0; i < n; ++i) { // @30
            dist[i] = words[i] == endWord ? 0 : n; // @31
        }
        for (int passId = 1; passId < n; ++passId) { // @33
            for (int u = 0; u < n; ++u) { // @34
                for (int v = 1; v < n; ++v) { // @35
                    if (near[u][v] == 1 && dist[v] + 1 < dist[u]) { // @36
                        dist[u] = dist[v] + 1; // @37
                    }
                }
            }
        }
        if (dist[0] == n) { // @42
            return out; // @43
        }
        int cur = 0; // @45
        out.push_back(beginWord); // @46
        while (dist[cur] > 0) { // @47
            for (int v = 1; v < n; ++v) { // @48
                if (near[cur][v] == 1 && dist[v] + 1 == dist[cur]) { // @49
                    cur = v; // @50
                    out.push_back(words[cur]); // @51
                    break; // @52
                }
            }
        }
        return out; // @56
    }
};
%%
auto a=in.line(), b=in.line();auto w=in.words();
in.check(regex_match(a,regex("[a-z]{1,8}")) && regex_match(b,regex("[a-z]{1,8}")) && a.size()==b.size() && w.size()<=12,"词长或词典规模无效。");
for(auto& x:w)in.check(x.size()==a.size() && regex_match(x,regex("[a-z]+")),"词典中必须是等长小写词。");
return s.findLadders(a,b,w);
