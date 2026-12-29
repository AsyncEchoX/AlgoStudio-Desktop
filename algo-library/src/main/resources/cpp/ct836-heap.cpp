class Solution {
public:
    int minRefuelStops(int target, int startFuel, const vector<vector<int>>& stations) { // @5
        int n = int(stations.size()); // @6
        long long reach = startFuel; // @7
        int stops = 0; // @8
        int i = 0; // @9
        priority_queue<int> fuel; // @10
        while (reach < target) { // @11
            while (i < n && stations[i][0] <= reach) { // @12
                fuel.push(stations[i][1]); // @13
                ++i; // @14
            }
            if (fuel.empty()) { // @16
                return -1; // @17
            }
            int extra = fuel.top(); fuel.pop(); // @19
            reach += extra; // @20
            ++stops; // @21
        }
        return stops; // @23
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
