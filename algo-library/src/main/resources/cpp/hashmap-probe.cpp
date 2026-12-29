class Solution {
public:
    vector<int> simulate(vector<vector<int>>& ops) { // @5
        int cap = 2 * int(ops.size()) + 1; // @6
        vector<int> keys = vector<int>(cap); // @7
        vector<int> values = vector<int>(cap); // @8
        fill(keys.begin(), keys.end(), -1); // @9
        vector<int> ans = vector<int>(); // @10
        for (const auto& op : ops) { // @11
            int key = op[1]; // @12
            int pos = key % cap; // @13
            int freeSlot = -1; // @14
            while (keys[pos] != -1 && keys[pos] != key) { // @15
                if (keys[pos] == -2 && freeSlot < 0) { // @16
                    freeSlot = pos; // @17
                }
                pos = (pos + 1) % cap; // @19
            }
            bool found = keys[pos] == key; // @21
            if (op[0] == 0) { // @22
                ans.push_back(found ? values[pos] : -1); // @23
            }
            if (op[0] == 1) { // @25
                if (!found && freeSlot >= 0) { // @26
                    pos = freeSlot; // @27
                }
                keys[pos] = key; // @29
                values[pos] = op[2]; // @30
            }
            if (op[0] == 2 && found) { // @32
                keys[pos] = -2; // @33
            }
        }
        return ans; // @36
    }
};
%%
auto ops = in.grid();
in.check(int(ops.size()) <= 48, "操作最多 48 次。"s);
for (const auto& event : ops) {
    in.check(int(event.size()) == 3 && (0 <= event[0] && event[0] <= 2) && (0 <= event[1] && event[1] <= 1000000) && (0 <= event[2] && event[2] <= 1000000) && (event[0] == 1 || event[2] == 0), "请使用三列的合法操作，键和值均在 0 至一百万之间。"s);
}
return s.simulate(ops);
