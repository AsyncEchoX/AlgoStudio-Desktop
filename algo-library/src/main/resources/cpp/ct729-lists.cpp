class Solution {
public:
    vector<int> distances(const vector<string>& words,const vector<string>& p,const vector<string>& q) { // @5
        int n = int(words.size()); // @6
        vector<int> out(p.size()); // @7
        unordered_map<string,vector<int>> index; // @8
        for (int i = 0; i < n; i++) { // @9
            index[words[i]].push_back(i); // @10
        }
        for (int i=0;i<int(p.size());i++) { // @12
            int best = n; // @13
            const auto &a=index.at(p[i]), &b=index.at(q[i]); // @14
            int x = 0, y = 0; // @15
            while (x<int(a.size()) && y<int(b.size())) { // @16
                int gap = a[x]-b[y]; // @17
                best = min(best,abs(gap)); // @18
                if (gap < 0) { // @19
                    x++; // @20
                } else { // @21
                    y++; // @22
                }
            }
            out[i] = best; // @25
        }
        return out; // @27
    }
};
%%
auto w=in.words(), p=in.words(), q=in.words();
in.check(!w.empty() && w.size()<=16 && p.size()==q.size() && !p.empty() && p.size()<=16,"词典与查询各 1 至 16 项，两列查询词等量。");
for(const auto& a:{w,p,q}) for(const auto& v:a) in.check(!v.empty() && v.size()<=7 && all_of(v.begin(),v.end(),[](char x){return x>='a' && x<='z';}),"每项为 1 至 7 个小写字母。");
set<string> known(w.begin(),w.end());
for(size_t i=0;i<p.size();i++) in.check(known.count(p[i]) && known.count(q[i]) && p[i]!=q[i],"查询词须不同且在词典中。");
return s.distances(w,p,q);
