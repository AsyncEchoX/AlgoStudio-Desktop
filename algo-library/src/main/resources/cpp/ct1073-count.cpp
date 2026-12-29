class Solution {
public:
    string arrangeWords(string text) { // @5
        string lower = text; lower[0] = char(tolower(lower[0])); // @6
        istringstream input(lower); vector<string> words; for (string w; input >> w;) words.push_back(w); // @7
        int n = int(words.size()); // @8
        vector<int> lengths(n); // @9
        for (int i = 0; i < n; ++i) { // @10
            lengths[i] = int(words[i].size()); // @11
        }
        int limit = int(text.size()); // @13
        vector<int> count(limit + 1); // @14
        for (int size : lengths) { // @15
            count[size] += 1; // @16
        }
        vector<int> next(limit + 1); // @18
        for (int i = 1; i < limit + 1; ++i) { // @19
            next[i] = next[i - 1] + count[i - 1]; // @20
        }
        vector<int> order(n); // @22
        for (int i = 0; i < n; ++i) { // @23
            int size = lengths[i]; // @24
            order[next[size]] = i; // @25
            next[size] += 1; // @26
        }
        vector<string> out; // @28
        for (int i : order) { // @29
            out.push_back(words[i]); // @30
        }
        string joined; for (const auto& w : out) { if (!joined.empty()) joined += " "; joined += w; }; // @32
        return char(toupper(joined[0])) + joined.substr(1); // @33
    }
};
%%
auto t=in.line();
in.check(t.size()<=64 && regex_match(t,regex("[A-Z][a-z]*( [a-z]+)*")),"句子格式无效。");
return s.arrangeWords(t);
