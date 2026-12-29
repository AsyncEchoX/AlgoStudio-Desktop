class Solution {
public:
    vector<int> search(const vector<string>& words, const vector<string>& pre, const vector<string>& suf) { // @5
        vector<int> out(pre.size()); // @6
        for (int j = 0; j < int(out.size()); j++) { // @7
            out[j] = -1; // @8
            for (int i = int(words.size()) - 1; i >= 0; i--) { // @9
                string w = words[i]; // @10
                if (w.starts_with(pre[j]) && w.ends_with(suf[j])) { // @11
                    out[j] = i; // @12
                    break; // @13
                }
            }
        }
        return out; // @17
    }
};
%%
auto w=in.words(), p=in.words(), q=in.words();
in.check(!w.empty() && w.size()<=16 && p.size()==q.size() && !p.empty() && p.size()<=16,"词典与查询各 1 至 16 项，前后缀等量。");
for(const auto& a:{w,p,q}) for(const auto& v:a) in.check(!v.empty() && v.size()<=7 && all_of(v.begin(),v.end(),[](char x){return x>='a' && x<='z';}),"每项为 1 至 7 个小写字母。");
return s.search(w,p,q);
