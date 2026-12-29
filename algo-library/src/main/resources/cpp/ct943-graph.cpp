class Solution {
public:
    string smallestStringWithSwaps(const string& s,const vector<vector<int>>& pairs) { // @5
        int n = s.size(); // @6
        string out = s; // @7
        vector<vector<int>> adj; // @8
        for (int i=0;i<n;i++) { // @9
            adj.emplace_back(); // @10
        }
        for (const auto& e:pairs) { // @12
            int u = e[0], v = e[1]; // @13
            adj[u].push_back(v); // @14
            adj[v].push_back(u); // @15
        }
        vector<int> seen(n); // @17
        for (int start=0;start<n;start++) { // @18
            if (!seen[start]) { // @19
                vector<int> ids; // @20
                vector<char> letters; // @21
                vector<int> stack; // @22
                seen[start] = true; // @23
                stack.push_back(start); // @24
                while (!stack.empty()) { // @25
                    int u = stack.back(); stack.pop_back(); // @26
                    ids.push_back(u); // @27
                    letters.push_back(s[u]); // @28
                    for (int v:adj[u]) { // @29
                        if (!seen[v]) { // @30
                            seen[v] = true; // @31
                            stack.push_back(v); // @32
                        }
                    }
                }
                sort(ids.begin(),ids.end()); // @36
                sort(letters.begin(),letters.end()); // @37
                for (int k=0;k<int(ids.size());k++) { // @38
                    out[ids[k]] = letters[k]; // @39
                }
            }
        }
        return out; // @43
    }
};
%%
auto a=in.line();
in.check(int(a.size())>=1 && a.size()<=20 && all_of(a.begin(),a.end(),[](char ch){return ch>='a' && ch<='z';}),"请输入长度为 1 至 20 的小写字母串。");
auto pairs=in.grid();
in.check(pairs.size()<=32,"至多 32 对交换。");
for(auto& e:pairs){
    in.check(e.size()==2,"每对两个下标。");
    for(int v:e) in.range(v,0,int(a.size())-1);
}
return s.smallestStringWithSwaps(a,pairs);
