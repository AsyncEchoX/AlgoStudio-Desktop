class Solution {
public:
    vector<vector<int>> groupThePeople(const vector<int>& sizes) { // @5
        vector<vector<int>> out; // @6
        int n=sizes.size(); // @7
        vector<vector<int>> pending; // @8
        for (int i=0;i<=n;i++) { // @9
            pending.emplace_back(); // @10
        }
        for (int i=0;i<n;i++) { // @12
            int k=sizes[i]; // @13
            pending[k].push_back(i); // @14
            if (int(pending[k].size())==k) { // @15
                out.push_back(pending[k]); // @16
                pending[k].clear(); // @17
            }
        }
        return out; // @20
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=40,"数量应为 1 至 40 项。");
for(int x:a) in.range(x,1,40);
int freq[41]={}; for(int x:a) freq[x]++; for(int x:a) in.check(freq[x]%x==0,"每种人数须能整组分配。"); return s.groupThePeople(a);
