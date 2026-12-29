class Solution {
public:
    vector<int> search(const vector<string>& words, const vector<string>& pre, const vector<string>& suf) { // @5
        vector<int> out(pre.size()); // @6
        unordered_map<string,int> index; // @7
        for (int i = 0; i < int(words.size()); i++) { // @8
            string w = words[i]; // @9
            int n = int(w.size()); // @10
            for (int a = 1; a <= n; a++) { // @11
                for (int b = 1; b <= n; b++) { // @12
                    string key = w.substr(0,a) + "#" + w.substr(n-b); // @13
                    index[key] = i; // @14
                }
            }
        }
        for (int j = 0; j < int(out.size()); j++) { // @18
            string key = pre[j] + "#" + suf[j]; // @19
            out[j] = index.count(key) ? index.at(key) : -1; // @20
        }
        return out; // @22
    }
};
%%
auto w=in.words(), p=in.words(), q=in.words();
in.check(!w.empty() && w.size()<=16 && p.size()==q.size() && !p.empty() && p.size()<=16,"词典与查询各 1 至 16 项，前后缀等量。");
for(const auto& a:{w,p,q}) for(const auto& v:a) in.check(!v.empty() && v.size()<=7 && all_of(v.begin(),v.end(),[](char x){return x>='a' && x<='z';}),"每项为 1 至 7 个小写字母。");
return s.search(w,p,q);
