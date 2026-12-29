class Solution {
public:
    vector<string> simulate(vector<string>& ops) { // @5
        vector<int> values = vector<int>(); // @6
        vector<string> ans = vector<string>(); // @7
        for (int p = 0; p < int(ops.size()); p += 2) { // @8
            string cmd = ops[p]; // @9
            int x = stoi(ops[p + 1]); // @10
            if (cmd == "getRandom"s) { // @11
                ans.push_back(to_string(values[x])); // @12
                continue; // @13
            }
            int pos = -1; // @15
            for (int j = 0; j < int(values.size()); ++j) { // @16
                if (values[j] == x) { // @17
                    pos = j; // @18
                    break; // @19
                }
            }
            if (cmd == "insert"s) { // @22
                if (pos < 0) { // @23
                    values.push_back(x); // @24
                }
                ans.push_back(pos < 0 ? "true"s : "false"s); // @26
            } else { // @27
                if (pos >= 0) { // @28
                    values[pos] = values.back(); // @29
                    values.pop_back(); // @30
                }
                ans.push_back(pos >= 0 ? "true"s : "false"s); // @32
            }
        }
        return ans; // @35
    }
};
%%
auto ops = in.words();
in.check(int(ops.size()) % 2 == 0 && int(ops.size()) <= 80, "每项操作包括一个指令和一个整数，最多 40 次操作。"s);
unordered_set<int> active = unordered_set<int>();
for (int pIn = 0; pIn < int(ops.size()); pIn += 2) {
    string nameIn = ops[pIn];
    int vIn = in.integer(ops[pIn + 1]);
    if (nameIn == "insert"s) {
        active.insert(vIn);
    } else {
        if (nameIn == "remove"s) {
            active.erase(vIn);
        } else {
            in.check(nameIn == "getRandom"s && (0 <= vIn && vIn < int(active.size())), "getRandom 后的签号必须是非空集合的有效下标。"s);
        }
    }
}
return s.simulate(ops);
