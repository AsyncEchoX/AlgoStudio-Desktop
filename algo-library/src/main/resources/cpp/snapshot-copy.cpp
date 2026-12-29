class Solution {
public:
    vector<int> snapshotArray(int length, vector<string>& ops) { // @5
        vector<int> current = vector<int>(length); // @6
        vector<vector<int>> history = vector<vector<int>>(); // @7
        vector<int> result = vector<int>(); // @8
        int p = 0; // @9
        while (p < int(ops.size())) { // @10
            if (ops[p] == "snap"s) { // @11
                result.push_back(int(history.size())); // @12
                history.push_back(current); // @13
                p += 1; // @14
            } else { // @15
                int index = stoi(ops[p + 1]); // @16
                int arg = stoi(ops[p + 2]); // @17
                if (ops[p] == "set"s) { // @18
                    current[index] = arg; // @19
                } else { // @20
                    result.push_back(history[arg][index]); // @21
                }
                p += 3; // @23
            }
        }
        return result; // @26
    }
};
%%
auto length = in.num();
auto ops = in.words();
in.check(1 <= length && length <= 24, "length 取值为 1 至 24。"s);
in.check(int(ops.size()) <= 84, "一行最多 84 项指令及参数。"s);
int pIn = 0;
int snapsIn = 0;
while (pIn < int(ops.size())) {
    string cmdIn = ops[pIn];
    if (cmdIn == "snap"s) {
        snapsIn += 1;
        pIn += 1;
    } else {
        in.check((cmdIn == "set"s || cmdIn == "get"s) && pIn + 2 < int(ops.size()), "set、get 后都需要两个参数。"s);
        int idxIn = in.integer(ops[pIn + 1]);
        int valIn = in.integer(ops[pIn + 2]);
        in.check(0 <= idxIn && idxIn < length, "下标超出数组范围。"s);
        in.check(cmdIn == "set"s || 0 <= valIn && valIn < snapsIn, "请查询已经保存的快照。"s);
        pIn += 3;
    }
}
return s.snapshotArray(length, ops);
