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
        vector<int> order(n); // @13
        for (int i = 0; i < n; ++i) { // @14
            order[i] = i; // @15
        }
        stable_sort(order.begin(), order.end(), [&](int i, int j) { return lengths[i] < lengths[j]; }); // @17
        vector<string> out; // @18
        for (int i : order) { // @19
            out.push_back(words[i]); // @20
        }
        string joined; for (const auto& w : out) { if (!joined.empty()) joined += " "; joined += w; }; // @22
        return char(toupper(joined[0])) + joined.substr(1); // @23
    }
};
%%
auto t=in.line();
in.check(t.size()<=64 && regex_match(t,regex("[A-Z][a-z]*( [a-z]+)*")),"句子格式无效。");
return s.arrangeWords(t);
