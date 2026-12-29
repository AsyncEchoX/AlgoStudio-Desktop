class Solution {
public:
    vector<long long> getModifiedArray(int n, vector<vector<int>>& updates) { // @5
        int q = int(updates.size()); // @6
        vector<long long> out(n); // @7
        for (auto& p : updates) { // @8
            int left = p[0]; // @9
            int right = p[1]; // @10
            for (int i = left; i < right + 1; ++i) { // @11
                out[i] += p[2]; // @12
            }
        }
        return out; // @15
    }
};
%%
int n=in.range(in.num(),1,32);
auto a=in.grid();
in.check(int(a.size())>=0 && int(a.size())<=32 && (int(a.size())==0 || int(a[0].size())==3),"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,-2147483648,2147483647);

for(auto& p:a)in.check(p[0]>=0 && p[0]<=p[1] && p[1]<n,"区间边界无效。");
return s.getModifiedArray(n,a);
