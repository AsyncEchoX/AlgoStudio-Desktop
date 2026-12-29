class Solution {
public:
    vector<int> simulate(int cap, vector<vector<int>>& ops) { // @5
        vector<int> keys = vector<int>(); // @6
        unordered_map<int, int> values = unordered_map<int, int>(); // @7
        unordered_map<int, int> freq = unordered_map<int, int>(); // @8
        unordered_map<int, int> stamp = unordered_map<int, int>(); // @9
        vector<int> ans = vector<int>(); // @10
        for (int time = 0; time < int(ops.size()); ++time) { // @11
            int key = ops[time][1]; // @12
            if (ops[time][0] == 0) { // @13
                ans.push_back((values.contains(key) ? values.at(key) : -1)); // @14
                if (!values.contains(key)) { // @15
                    continue; // @16
                }
            }
            if (cap == 0) { // @19
                continue; // @20
            }
            if (!values.contains(key)) { // @22
                if (int(keys.size()) == cap) { // @23
                    int index = 0; // @24
                    for (int j = 1; j < int(keys.size()); ++j) { // @25
                        int x = keys[j]; // @26
                        int y = keys[index]; // @27
                        if (freq[x] < freq[y] || freq[x] == freq[y] && stamp[x] < stamp[y]) { // @28
                            index = j; // @29
                        }
                    }
                    int lost = keys[index]; // @32
                    values.erase(lost); // @33
                    freq.erase(lost); // @34
                    stamp.erase(lost); // @35
                    keys.erase(keys.begin() + index); // @36
                }
                keys.push_back(key); // @38
                freq[key] = 0; // @39
            }
            if (ops[time][0] == 1) { // @41
                values[key] = ops[time][2]; // @42
            }
            stamp[key] = time; // @44
            freq[key] += 1; // @45
        }
        return ans; // @47
    }
};
%%
auto cap = in.num();
auto ops = in.grid();
in.check(0 <= cap && cap <= 12, "cap 取值为 0 至 12。"s);
in.check(int(ops.size()) <= 40, "最多四十个操作。"s);
for (const auto& op : ops) {
    in.check(int(op.size()) == 3 && (0 <= op[0] && op[0] <= 1) && op[1] >= 0 && op[2] >= 0 && (op[0] != 0 || op[2] == 0), "每行输入 1 k v 或 0 k 0，键值为非负整数。"s);
}
return s.simulate(cap, ops);
