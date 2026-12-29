class Solution {
public:
    vector<string> getFolderNames(vector<string>& names) { // @5
        int n = int(names.size()); // @6
        vector<string> out; // @7
        for (int i = 0; i < n; ++i) { // @8
            string base = names[i]; // @9
            string chosen = base; // @10
            bool taken = false; // @11
            vector<int> used(i + 2); // @12
            string prefix = base + "("; // @13
            for (const string& old : out) { // @14
                if (old == base) { // @15
                    taken = true; // @16
                }
                if (old.starts_with(prefix) && old.ends_with(")")) { // @18
                    string digits = old.substr(prefix.size(), old.size() - prefix.size() - 1); // @19
                    if (regex_match(digits, regex("[1-9][0-9]?"))) { // @20
                        int value = stoi(digits); // @21
                        if (value <= i + 1) { // @22
                            used[value] = 1; // @23
                        }
                    }
                }
            }
            if (taken) { // @28
                int k = 1; // @29
                while (used[k] == 1) { // @30
                    k += 1; // @31
                }
                chosen = base + "(" + to_string(k) + ")"; // @33
            }
            out.push_back(chosen); // @35
        }
        return out; // @37
    }
};
%%
auto a=in.words();
in.check(int(a.size()) >= 1 && int(a.size()) <= 32,"名称数量无效。");
for(auto& t:a)in.check(regex_match(t,regex("[a-z0-9()]{1,20}")),"名称格式无效。");
return s.getFolderNames(a);
