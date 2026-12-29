class Solution {
public:
    bool carPooling(vector<vector<int>>& trips, int capacity) { // @5
        int n = int(trips.size()); // @6
        vector<int> delta(31); // @7
        for (int i = 0; i < n; ++i) { // @8
            delta[trips[i][1]] += trips[i][0]; // @9
            delta[trips[i][2]] -= trips[i][0]; // @10
        }
        int load = 0; // @12
        for (int p = 0; p < 31; ++p) { // @13
            load += delta[p]; // @14
            if (load > capacity) { // @15
                return false; // @16
            }
        }
        return true; // @19
    }
};
%%
auto a=in.grid(); int k=in.range(in.num(),1,100);
in.check(!a.empty() && a.size()<=16 && a[0].size()==3,"需要行程三元组。");
for(auto& x:a) {in.range(x[0],1,100); in.range(x[1],0,29); in.range(x[2],x[1]+1,30);}
return s.carPooling(a,k);
