class Solution {
public:
    string longestWord(const vector<string>& words) { // @5
        int n = int(words.size()); // @6
        string best = ""; // @7
        int capacity = 1; // @8
        for (int i = 0; i < n; ++i) { // @9
            capacity += int(words[i].size()); // @10
        }
        vector<vector<int>> child(capacity, vector<int>(26)); // @12
        vector<int> end(capacity); // @13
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
            int node = 0; // @30
            bool ok = true; // @31
            for (int j = 0; j < int(word.size()); ++j) { // @32
                int x = word[j] - 'a'; // @33
                node = child[node][x]; // @34
                if (end[node] == 0) { // @35
                    ok = false; // @36
                }
            }
            bool earlier = word.size() == best.size() && word < best; // @39
            if (ok && (int(word.size()) > int(best.size()) || earlier)) { // @40
                best = word; // @41
            }
        }
        return best; // @44
    }
};
%%
auto a=in.words(); in.range(int(a.size()),1,32);
for(const auto& w:a) { in.range(int(w.size()),1,16); for(char ch:w) in.check(ch>='a' && ch<='z',"请检查单词字符。"); }
return s.longestWord(a);
