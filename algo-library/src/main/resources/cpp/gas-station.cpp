class Solution {
public:
    int canCompleteCircuit(const vector<int>& gas, const vector<int>& cost) { // @5
        int start = 0; // @6
        long long tank = 0, total = 0; // @7 64 位整数分别维护局部和与总和
        for (int i = 0; i < int(gas.size()); ++i) { // @8
            long long delta = 1LL * gas[i] - cost[i]; // @9
            total += delta; // @10
            tank += delta; // @11
            if (tank < 0) { // @12
                start = i + 1; // @13
                tank = 0; // @14
            }
        }
        return !gas.empty() && total >= 0 ? start : -1; // @17
    }
};
%%
auto gas = in.ints();
auto cost = in.ints();
in.check(gas.size() == cost.size(), "两行站点数必须相同");
for (int x : gas) in.check(x >= 0, "加油量必须非负");
for (int x : cost) in.check(x >= 0, "耗油量必须非负");
return s.canCompleteCircuit(gas, cost);
