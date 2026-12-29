class Solution {
public:
    vector<int> simulate(const vector<string>& ops) { // @5
        vector<int> out; // @6
        vector<array<int,26>> next; // @7
        next.push_back({}); // @8
        unordered_set<int> end; // @9
        for (const auto& t:ops) { // @10
            string w=t.substr(1); // @11
            if (t[0]=='+') { // @12
                int u = 0; // @13
                for (char c:w) { // @14
                    int k = c-'a'; // @15
                    if (next[u][k]==0) { // @16
                        next[u][k]=int(next.size()); // @17
                        next.push_back({}); // @18
                    }
                    u=next[u][k]; // @20
                }
                end.insert(u); // @22
            } else { // @23
                vector<int> active{0}; // @24
                for (char c:w) { // @25
                    vector<int> layer; // @26
                    int lo = c=='.' ? 0 : c-'a'; // @27
                    int hi = c=='.' ? 26 : lo+1; // @28
                    for (int u : active) { // @29
                        for (int k=lo;k<hi;k++) { // @30
                            int v = next[u][k]; // @31
                            if (v!=0) { // @32
                                layer.push_back(v); // @33
                            }
                        }
                    }
                    active=std::move(layer); // @37
                }
                bool ok=false; // @39
                for (int u : active) { // @40
                    if (end.count(u)) { // @41
                        ok = true; // @42
                        break; // @43
                    }
                }
                out.push_back(ok?1:0); // @46
            }
        }
        return out; // @49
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
