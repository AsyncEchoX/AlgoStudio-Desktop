class Solution {
public:
    bool carPooling(vector<vector<int>>& trips, int capacity) { // @5
        int n = int(trips.size()); // @6
        for (int i = 0; i < n; ++i) { // @7
            int p = trips[i][1]; // @8
            int load = 0; // @9
            for (int j = 0; j < n; ++j) { // @10
                if (trips[j][1] <= p && p < trips[j][2]) { // @11
                    load += trips[j][0]; // @12
                }
            }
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
