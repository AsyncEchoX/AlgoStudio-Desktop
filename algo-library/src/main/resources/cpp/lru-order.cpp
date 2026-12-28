class Solution {
public:
    vector<int> apply(int capacity, const vector<vector<int>>& ops) { // @5
        vector<array<int,2>> order; // @6
        vector<int> out; // @7
        for (auto op : ops) { // @8
            int i = 0; // @9
            while (i < int(order.size()) && order[i][0] != op[1]) { // @10
                i++; // @11
            }
            bool hit = i < int(order.size()); // @13
            int value = op[2]; // @14
            if (op[0] == 0) { // @15
                value = hit ? order[i][1] : -1; // @16
                out.push_back(value); // @17
                if (!hit) continue; // @18
            }
            if (hit) order.erase(order.begin()+i); // @20
            order.push_back({op[1], value}); // @21
            if (int(order.size()) > capacity) { // @22
                order.erase(order.begin()); // @23
            }
        }
        return out; // @26
    }
};
%%
int capacity = in.range(in.num(), 1, 12);
auto ops = in.grid();
in.check(ops.size() <= 40, "最多 40 条缓存操作");
for (const auto& row : ops)
    in.check(row.size() == 3 && (row[0] == 1 || (row[0] == 0 && row[2] == 0)), "写入用 1 k v，读取用 0 k 0");
return s.apply(capacity, ops);
