class Solution {
public:
    vector<int> simulate(const vector<vector<int>>& ops) { // @5
        vector<int> out; // @6
        int cap = max(17, int(ops.size())); // @7
        vector<vector<int>> table; // @8
        for (int i = 0; i < cap; i++) { // @9
            table.emplace_back(); // @10
        }
        for (const auto& op : ops) { // @12
            int key = op[1]; // @13
            auto& chain = table[key % cap]; // @14
            int pos = int(find(chain.begin(), chain.end(), key) - chain.begin()); // @15
            if (pos == int(chain.size())) pos = -1; // 未找到时统一为负一。
            if (op[0] == 0) { // @16
                out.push_back(pos < 0 ? 0 : 1); // @17
            }
            if (op[0] == 1 && pos < 0) { // @19
                chain.push_back(key); // @20
            }
            if (op[0] == 2 && pos >= 0) { // @22
                chain.erase(chain.begin() + pos); // @23
            }
        }
        return out; // @26
    }
};
%%
auto a=in.grid();
in.check(a.size()<=48,"至多 48 项。");
for(auto& p:a) in.check(p.size()==2 && p[0]>=0 && p[0]<=2 && p[1]>=0 && p[1]<=1000000,"操作或键无效。");
return s.simulate(a);
