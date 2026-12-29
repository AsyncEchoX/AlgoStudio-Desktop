class Solution {
public:
    vector<int> simulate(const vector<string>& ops) { // @5
        vector<int> out; // @6
        unordered_map<int,vector<string>> groups; // @7
        for (const auto& t:ops) { // @8
            string w=t.substr(1); // @9
            if (t[0]=='+') { // @10
                groups[int(w.size())].push_back(w); // @11
            } else { // @12
                bool ok=false; // @13
                for (const auto& word:groups[int(w.size())]) { // @14
                    int j = 0; // @15
                    while (j<int(w.size()) && (w[j]=='.' || w[j]==word[j])) { // @16
                        j++; // @17
                    }
                    if (j==int(w.size())) { // @19
                        ok = true; // @20
                        break; // @21
                    }
                }
                out.push_back(ok?1:0); // @24
            }
        }
        return out; // @27
    }
};
%%
auto ops=in.words();
in.check(ops.size()<=30,"最多 30 项。");
for(auto& t:ops){
    in.check(t.size()>=2 && t.size()<=13 && (t[0]=='+' || t[0]=='?'),"添加或查询格式有误。");
    for(size_t i=1;i<t.size();i++) in.check((t[i]>='a' && t[i]<='z') || (t[0]=='?' && t[i]=='.'),"添加或查询格式有误。");
}
return s.simulate(ops);
