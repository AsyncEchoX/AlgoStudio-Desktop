class Solution {
public:
    int numSimilarGroups(vector<string>& words) { // @5
        int n = int(words.size()); // @6
        int width = int(words[0].size()); // @7
        unordered_set<string> rest(words.begin(), words.end()); // @8
        deque<string> q; // @9
        int groups = 0; // @10
        for (const auto& start : words) { // @11
            if (rest.count(start)) { // @12
                groups += 1; // @13
                rest.erase(start); // @14
                q.push_back(start); // @15
                while (!q.empty()) { // @16
                    string word = q.front(); q.pop_front(); // @17
                    string chars = word; // @18
                    for (int i = 0; i < width; ++i) { // @19
                        for (int j = i + 1; j < width; ++j) { // @20
                            char tmp = chars[i]; // @21
                            chars[i] = chars[j]; // @22
                            chars[j] = tmp; // @23
                            string next = chars; // @24
                            if (rest.count(next)) { // @25
                                rest.erase(next); // @26
                                q.push_back(next); // @27
                            }
                            chars[j] = chars[i]; // @29
                            chars[i] = tmp; // @30
                        }
                    }
                }
            }
        }
        return groups; // @36
    }
};
%%
auto w=in.words();
in.check(int(w.size()) >= 1 && int(w.size()) <= 14,"单词数无效。");
string base=w[0];sort(base.begin(),base.end());
for(auto x:w){sort(x.begin(),x.end());in.check(regex_match(x,regex("[a-z]{1,9}"))&&x==base,"单词必须互为异位词。");}
return s.numSimilarGroups(w);
