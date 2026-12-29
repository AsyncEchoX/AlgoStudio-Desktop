class Solution {
public:
    vector<vector<int>> groupThePeople(const vector<int>& sizes) { // @5
        vector<vector<int>> out; // @6
        int n=sizes.size(); // @7
        vector<int> ids; // @8
        vector<vector<int>> done; // @9
        for (int i=0;i<n;i++) { // @10
            ids.push_back(i); // @11
            done.emplace_back(); // @12
        }
        stable_sort(ids.begin(),ids.end(),[&](int a,int b){return sizes[a]<sizes[b];}); // @14
        int start=0; // @15
        while (start<n) { // @16
            int k=sizes[ids[start]]; // @17
            int end=ids[start+k-1]; // @18
            for (int j=start;j<start+k;j++) { // @19
                done[end].push_back(ids[j]); // @20
            }
            start+=k; // @22
        }
        for (const auto& row:done) { // @24
            if (!row.empty()) { // @25
                out.push_back(row); // @26
            }
        }
        return out; // @29
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=40,"数量应为 1 至 40 项。");
for(int x:a) in.range(x,1,40);
int freq[41]={}; for(int x:a) freq[x]++; for(int x:a) in.check(freq[x]%x==0,"每种人数须能整组分配。"); return s.groupThePeople(a);
