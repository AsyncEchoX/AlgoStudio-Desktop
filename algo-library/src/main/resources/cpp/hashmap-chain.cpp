class Solution {
public:
    vector<int> simulate(vector<vector<int>>& ops) { // @5
        int capacity = std::max(17, int(ops.size())); // @6
        vector<vector<int>> keys = vector<vector<int>>(); // @7
        vector<vector<int>> values = vector<vector<int>>(); // @8
        for (int i = 0; i < capacity; ++i) { // @9
            keys.push_back(vector<int>()); // @10
            values.push_back(vector<int>()); // @11
        }
        vector<int> ans = vector<int>(); // @13
        for (const auto& op : ops) { // @14
            int key = op[1]; // @15
            int bucket = key % capacity; // @16
            int pos = -1; // @17
            for (int j = 0; j < int(keys[bucket].size()); ++j) { // @18
                if (keys[bucket][j] == key) { // @19
                    pos = j; // @20
                    break; // @21
                }
            }
            if (op[0] == 0) { // @24
                ans.push_back(pos < 0 ? -1 : values[bucket][pos]); // @25
            }
            if (op[0] == 1) { // @27
                if (pos < 0) { // @28
                    keys[bucket].push_back(key); // @29
                    values[bucket].push_back(op[2]); // @30
                } else { // @31
                    values[bucket][pos] = op[2]; // @32
                }
            }
            if (op[0] == 2 && pos >= 0) { // @35
                keys[bucket].erase(keys[bucket].begin() + pos); // @36
                values[bucket].erase(values[bucket].begin() + pos); // @37
            }
        }
        return ans; // @40
    }
};
%%
auto ops = in.grid();
in.check(int(ops.size()) <= 48, "操作最多 48 次。"s);
for (const auto& event : ops) {
    in.check(int(event.size()) == 3 && (0 <= event[0] && event[0] <= 2) && (0 <= event[1] && event[1] <= 1000000) && (0 <= event[2] && event[2] <= 1000000) && (event[0] == 1 || event[2] == 0), "请使用三列的合法操作，键和值均在 0 至一百万之间。"s);
}
return s.simulate(ops);
