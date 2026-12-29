class Solution {
public:
    int canCompleteCircuit(vector<int>& gas, vector<int>& cost) { // @5
        int n = int(gas.size()); // @6
        for (int start = 0; start < n; ++start) { // @7
            long long tank = static_cast<long long>(0); // @8
            int steps = 0; // @9
            while (steps < n) { // @10
                int pos = (start + steps) % n; // @11
                tank += static_cast<long long>(gas[pos]) - cost[pos]; // @12
                if (tank < 0) { // @13
                    break; // @14
                }
                steps += 1; // @16
            }
            if (steps == n) { // @18
                return start; // @19
            }
        }
        return -1; // @22
    }
};
%%
auto gas = in.ints();
auto cost = in.ints();
in.check(0 <= int(gas.size()) && int(gas.size()) <= 128, "gas 长度应在 0 到 128 之间。"s);
for (int item : gas) {
    in.check(0 <= item && item <= 2147483647, "gas 每个值应在 0 至 2147483647 之间。"s);
}
in.check(0 <= int(cost.size()) && int(cost.size()) <= 128, "cost 长度应在 0 到 128 之间。"s);
for (int item : cost) {
    in.check(0 <= item && item <= 2147483647, "cost 每个值应在 0 至 2147483647 之间。"s);
}
in.check(int(gas.size()) == int(cost.size()), "两行的站数须相同。"s);
return s.canCompleteCircuit(gas, cost);
