class Solution {
public:
    int numMatchingSubseq(const string& text, const vector<string>& words) { // @5
        int n = int(text.size()); // @6
        vector<vector<int>> pos; // @7
        for (int i = 0; i < 26; ++i) { // @8
            pos.push_back({}); // @9
        }
        for (int i = 0; i < n; ++i) { // @11
            pos[text[i]-'a'].push_back(i); // @12
        }
        int total = 0; // @14
        for (const auto& word : words) { // @15
            int matched = 0; // @16
            int size = int(word.size()); // @17
            int last = -1; // @18
            while (matched < size) { // @19
                const auto& a = pos[word[matched]-'a']; // @20
                int left = 0; // @21
                int right = int(a.size()); // @22
                while (left < right) { // @23
                    int mid = (left + right) / 2; // @24
                    if (a[mid] <= last) { // @25
                        left = mid + 1; // @26
                    }
                    else { // @28
                        right = mid; // @29
                    }
                }
                if (left == int(a.size())) { // @32
                    break; // @33
                }
                last = a[left]; // @35
                matched += 1; // @36
            }
            if (matched == size) { // @38
                total += 1; // @39
            }
        }
        return total; // @42
    }
};
%%
auto t = in.line(); auto w = in.words();
in.check(regex_match(t, regex("[a-z]{1,40}")) && !w.empty() && w.size() <= 16,"需要小写串和单词表。");
for(const auto& x : w) in.check(regex_match(x, regex("[a-z]{1,12}")), "需要小写单词。");
return s.numMatchingSubseq(t,w);
