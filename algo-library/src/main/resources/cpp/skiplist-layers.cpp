class Solution {
public:
    vector<string> runSkiplist(vector<string>& ops) { // @5
        vector<string> out = vector<string>(); // @6
        vector<int> keys = vector<int>(int(ops.size()) / 2 + 1); // @7
        vector<vector<int>> links = vector<vector<int>>(6, vector<int>(int(keys.size()))); // @8
        int allocated = 0; // @9
        int i = 0; // @10
        while (i < int(ops.size())) { // @11
            string cmd = ops[i]; // @12
            int target = stoi(ops[i + 1]); // @13
            i += 2; // @14
            vector<int> prev = vector<int>(6); // @15
            int pos = 0; // @16
            for (int level = 5; level > -1; --level) { // @17
                while (links[level][pos] != 0 && keys[links[level][pos]] < target) { // @18
                    pos = links[level][pos]; // @19
                }
                prev[level] = pos; // @21
            }
            int candidate = links[0][pos]; // @23
            bool found = candidate != 0 && keys[candidate] == target; // @24
            if (cmd == "add"s) { // @25
                int height = stoi(ops[i]); // @26
                i += 1; // @27
                allocated += 1; // @28
                keys[allocated] = target; // @29
                for (int level = 0; level < height; ++level) { // @30
                    pos = prev[level]; // @31
                    links[level][allocated] = links[level][pos]; // @32
                    links[level][pos] = allocated; // @33
                }
            } else { // @35
                out.push_back(found ? "true"s : "false"s); // @36
                if (cmd == "erase"s && found) { // @37
                    for (int level = 5; level > -1; --level) { // @38
                        pos = prev[level]; // @39
                        if (links[level][pos] == candidate) { // @40
                            links[level][pos] = links[level][candidate]; // @41
                        }
                    }
                }
            }
        }
        return out; // @47
    }
};
%%
auto ops = in.words();
in.check(int(ops.size()) <= 96, "最多 96 个词元。"s);
int kIn = 0;
int countIn = 0;
while (kIn < int(ops.size())) {
    string opIn = ops[kIn];
    in.check(opIn == "add"s || opIn == "search"s || opIn == "erase"s, "需要 add、search 或 erase。"s);
    in.check(kIn + 1 < int(ops.size()), "操作缺少整数值。"s);
    in.integer(ops[kIn + 1]);
    kIn += 2;
    if (opIn == "add"s) {
        in.check(kIn < int(ops.size()), "add 后应写入值和节点高度。"s);
        int heightIn = in.integer(ops[kIn]);
        in.check(1 <= heightIn && heightIn <= 6, "高度应为 1 至 6。"s);
        kIn += 1;
    }
    countIn += 1;
}
in.check(countIn <= 32, "最多 32 次操作。"s);
return s.runSkiplist(ops);
