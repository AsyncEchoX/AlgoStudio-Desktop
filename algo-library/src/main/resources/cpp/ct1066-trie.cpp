class Solution {
public:
    vector<string> findAllConcatenatedWordsInADict(const vector<string>& words) { // @5
        int n = int(words.size()); // @6
        vector<string> ans; // @7
        int cap = 1; // @8
        for (int i = 0; i < n; ++i) { // @9
            cap += int(words[i].size()); // @10
        }
        vector<vector<int>> child(cap, vector<int>(26)); // @12
        vector<int> end(cap); // @13
        int count = 1; // @14
        for (int i = 0; i < n; ++i) { // @15
            string word = words[i]; // @16
            int node = 0; // @17
            for (int j = 0; j < int(word.size()); ++j) { // @18
                int x = word[j] - 'a'; // @19
                if (child[node][x] == 0) { // @20
                    child[node][x] = count; // @21
                    ++count; // @22
                }
                node = child[node][x]; // @24
            }
            end[node] = 1; // @26
        }
        for (int i = 0; i < n; ++i) { // @28
            string word = words[i]; // @29
            int m = int(word.size()); // @30
            vector<int> q(m + 1); // @31
            vector<int> seen(m + 1); // @32
            seen[0] = 1; // @33
            int head = 0; // @34
            int tail = 1; // @35
            while (head < tail) { // @36
                int l = q[head]; // @37
                ++head; // @38
                int node = 0; // @39
                int r = l; // @40
                while (r < m && node >= 0) { // @41
                    int x = word[r] - 'a'; // @42
                    node = child[node][x] - 1; // @43
                    ++r; // @44
                    if (node >= 0) { // @45
                        ++node; // @46
                        if (end[node] == 1 && seen[r] == 0 && (l > 0 || r < m)) { // @47
                            seen[r] = 1; // @48
                            q[tail] = r; // @49
                            ++tail; // @50
                        }
                    }
                }
            }
            if (seen[m] == 1) { // @55
                ans.push_back(word); // @56
            }
        }
        sort(ans.begin(), ans.end()); // @59
        return ans; // @60
    }
};
%%
auto a=in.words(); in.range(int(a.size()),1,32);
for(const auto& w:a) { in.range(int(w.size()),1,16); for(char ch:w) in.check(ch>='a' && ch<='z',"请检查单词字符。"); }
in.check(set<string>(a.begin(),a.end()).size()==a.size(),"元素不能重复。");
return s.findAllConcatenatedWordsInADict(a);
