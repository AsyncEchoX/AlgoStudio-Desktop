class Solution {
public:
    vector<int> apply(int capacity, const vector<vector<int>>& ops) { // @5
        unordered_map<int,int> values; // @6
        map<int,int> when; // @7
        vector<int> out; // @8
        for (int clock = 0; clock < int(ops.size()); clock++) { // @9
            int key = ops[clock][1]; // @10
            bool hit = values.count(key); // @11
            if (ops[clock][0] == 0) { // @12
                out.push_back(hit ? values.at(key) : -1); // @13
                if (!hit) continue; // @14
            } else { // @15
                if (!hit && int(values.size()) == capacity) { // @16
                    int victim = 0, oldest = INT_MAX; // @17
                    for (auto [k, stamp] : when) { // @18
                        if (stamp < oldest) { // @21
                            oldest = stamp; // @22
                            victim = k; // @23
                        }
                    }
                    values.erase(victim); // @26
                    when.erase(victim); // @27
                }
                values[key] = ops[clock][2]; // @29
            }
            when[key] = clock; // @31
        }
        return out; // @33
    }
};
%%
int capacity = in.range(in.num(), 1, 12);
auto ops = in.grid();
in.check(ops.size() <= 40, "最多 40 条缓存操作");
for (const auto& row : ops)
    in.check(row.size() == 3 && (row[0] == 1 || (row[0] == 0 && row[2] == 0)), "写入用 1 k v，读取用 0 k 0");
return s.apply(capacity, ops);
