class Solution {
public:
    vector<string> simulate(vector<string>& ops) { // @5
        vector<int> values = vector<int>(); // @6
        unordered_map<int, int> indexMap = unordered_map<int, int>(); // @7
        vector<string> ans = vector<string>(); // @8
        for (int p = 0; p < int(ops.size()); p += 2) { // @9
            string cmd = ops[p]; // @10
            int x = stoi(ops[p + 1]); // @11
            if (cmd == "getRandom"s) { // @12
                ans.push_back(to_string(values[x])); // @13
                continue; // @14
            }
            bool exists = indexMap.contains(x); // @16
            if (cmd == "insert"s) { // @17
                if (!exists) { // @18
                    indexMap[x] = int(values.size()); // @19
                    values.push_back(x); // @20
                }
                ans.push_back(exists ? "false"s : "true"s); // @22
            } else { // @23
                if (exists) { // @24
                    int pos = indexMap[x]; // @25
                    int last = values.back(); // @26
                    values[pos] = last; // @27
                    indexMap[last] = pos; // @28
                    values.pop_back(); // @29
                    indexMap.erase(x); // @30
                }
                ans.push_back(exists ? "true"s : "false"s); // @32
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
