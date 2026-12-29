class Solution {
public:
    vector<bool> simulate(const vector<vector<int>>& events) { // @5
        vector<bool> out; // @6
        vector<vector<int>> saved; // @7
        for (const auto& e:events) { // @8
            int start = e[0], end = e[1]; // @9
            int l = 0; // @10
            int r = saved.size(); // @11
            while (l<r) { // @12
                int m = (l+r)/2; // @13
                if (saved[m][0]<start) { // @14
                    l = m+1; // @15
                } else { // @16
                    r = m; // @17
                }
            }
            bool left = l==0 || saved[l-1][1]<=start; // @20
            bool right = l==int(saved.size()) || end<=saved[l][0]; // @21
            bool ok = left && right; // @22
            if (ok) { // @23
                saved.insert(saved.begin()+l,e); // @24
            }
            out.push_back(ok); // @26
        }
        return out; // @28
    }
};
%%
auto a=in.grid();
in.check(a.size()<=20,"最多 20 次预约。");
for(auto& x:a) in.check(x.size()==2 && x[0]>=0 && x[0]<x[1] && x[1]<=1000000000,"预约需要递增的合法起止时间。");
return s.simulate(a);
