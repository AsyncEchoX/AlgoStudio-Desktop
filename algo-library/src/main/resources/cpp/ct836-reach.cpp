class Solution {
public:
    int minRefuelStops(int target, int startFuel, const vector<vector<int>>& stations) { // @5
        int n = int(stations.size()); // @6
        vector<long long> far(n + 1); // @7
        fill(far.begin(), far.end(), -1); // @8
        far[0] = startFuel; // @9
        for (int i = 0; i < n; ++i) { // @10
            for (int k = i; k >= 0; --k) { // @11
                if (far[k] >= stations[i][0]) { // @12
                    far[k + 1] = max(far[k + 1], far[k] + stations[i][1]); // @13
                }
            }
        }
        for (int k = 0; k <= n; ++k) { // @17
            if (far[k] >= target) { // @18
                return k; // @19
            }
        }
        return -1; // @22
    }
};
%%
int target=in.range(in.num(),1,1000000000);
int start=in.range(in.num(),0,1000000000);
auto stations=in.grid();
in.range(int(stations.size()),0,48);
int last=0;
for(const auto& row:stations){
    in.range(int(row.size()),2,2);
    in.range(row[0],last+1,target-1);
    in.range(row[1],1,1000000000);
    last=row[0];
}
return s.minRefuelStops(target,start,stations);
