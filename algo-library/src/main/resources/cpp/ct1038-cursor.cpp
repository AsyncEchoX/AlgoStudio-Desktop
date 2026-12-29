class Solution {
public:
    vector<string> getFolderNames(vector<string>& names) { // @5
        int n = int(names.size()); // @6
        vector<string> out; // @7
        unordered_map<string,int> next; // @8
        for (int i = 0; i < n; ++i) { // @9
            string base = names[i]; // @10
            string chosen = base; // @11
            if (next.count(base) > 0) { // @12
                int k = next.at(base); // @13
                while (next.count(chosen)) { // @14
                    chosen = base + "(" + to_string(k) + ")"; // @15
                    k += 1; // @16
                }
                next[base] = k; // @18
            }
            next[chosen] = 1; // @20
            out.push_back(chosen); // @21
        }
        return out; // @23
    }
};
%%
auto a=in.words();
in.check(int(a.size()) >= 1 && int(a.size()) <= 32,"名称数量无效。");
for(auto& t:a)in.check(regex_match(t,regex("[a-z0-9()]{1,20}")),"名称格式无效。");
return s.getFolderNames(a);
