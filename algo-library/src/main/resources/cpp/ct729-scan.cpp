class Solution {
public:
    vector<int> distances(const vector<string>& words,const vector<string>& p,const vector<string>& q) { // @5
        int n = int(words.size()); // @6
        vector<int> out(p.size()); // @7
        for (int i=0;i<int(p.size());i++) { // @8
            int best = n; // @9
            int x = -1, y = -1; // @10
            for (int j = 0; j < n; j++) { // @11
                if (words[j]==p[i]) { // @12
                    x = j; // @13
                }
                if (words[j]==q[i]) { // @15
                    y = j; // @16
                }
                if (x>=0 && y>=0) { // @18
                    best = min(best,abs(x-y)); // @19
                }
            }
            out[i] = best; // @22
        }
        return out; // @24
    }
};
%%
auto w=in.words(), p=in.words(), q=in.words();
in.check(!w.empty() && w.size()<=16 && p.size()==q.size() && !p.empty() && p.size()<=16,"词典与查询各 1 至 16 项，两列查询词等量。");
for(const auto& a:{w,p,q}) for(const auto& v:a) in.check(!v.empty() && v.size()<=7 && all_of(v.begin(),v.end(),[](char x){return x>='a' && x<='z';}),"每项为 1 至 7 个小写字母。");
set<string> known(w.begin(),w.end());
for(size_t i=0;i<p.size();i++) in.check(known.count(p[i]) && known.count(q[i]) && p[i]!=q[i],"查询词须不同且在词典中。");
return s.distances(w,p,q);
