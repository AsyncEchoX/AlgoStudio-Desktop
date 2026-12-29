class Solution {
public:
    vector<long long> getModifiedArray(int n, vector<vector<int>>& updates) { // @5
        int q = int(updates.size()); // @6
        vector<long long> out(n); // @7
        vector<long long> delta(n + 1); // @8
        for (auto& p : updates) { // @9
            int left = p[0]; // @10
            int right = p[1]; // @11
            delta[left] += p[2]; // @12
            delta[right + 1] -= p[2]; // @13
        }
        long long active = 0; // @15
        for (int i = 0; i < n; ++i) { // @16
            active += delta[i]; // @17
            out[i] = active; // @18
        }
        return out; // @20
    }
};
%%
int n=in.range(in.num(),1,32);
auto a=in.grid();
in.check(int(a.size())>=0 && int(a.size())<=32 && (int(a.size())==0 || int(a[0].size())==3),"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,-2147483648,2147483647);

for(auto& p:a)in.check(p[0]>=0 && p[0]<=p[1] && p[1]<n,"区间边界无效。");
return s.getModifiedArray(n,a);
