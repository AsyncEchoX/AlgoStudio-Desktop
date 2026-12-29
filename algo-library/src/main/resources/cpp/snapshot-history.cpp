class Solution {
public:
    vector<int> snapshotArray(int length, vector<string>& ops) { // @5
        vector<vector<int>> versions = vector<vector<int>>(); // @6
        vector<vector<int>> values = vector<vector<int>>(); // @7
        for (int i = 0; i < length; ++i) { // @8
            versions.push_back(vector<int>()); // @9
            values.push_back(vector<int>()); // @10
        }
        int version = 0; // @12
        int p = 0; // @13
        vector<int> result = vector<int>(); // @14
        while (p < int(ops.size())) { // @15
            if (ops[p] == "snap"s) { // @16
                result.push_back(version); // @17
                version += 1; // @18
                p += 1; // @19
                continue; // @20
            }
            int index = stoi(ops[p + 1]); // @22
            int arg = stoi(ops[p + 2]); // @23
            int size = int(versions[index].size()); // @24
            if (ops[p] == "set"s) { // @25
                if (size > 0 && versions[index][size - 1] == version) { // @26
                    values[index][size - 1] = arg; // @27
                } else { // @28
                    versions[index].push_back(version); // @29
                    values[index].push_back(arg); // @30
                }
            } else { // @32
                int left = 0; // @33
                int right = size; // @34
                while (left < right) { // @35
                    int mid = (left + right) / 2; // @36
                    if (versions[index][mid] <= arg) { // @37
                        left = mid + 1; // @38
                    } else { // @39
                        right = mid; // @40
                    }
                }
                int value = left == 0 ? 0 : values[index][left - 1]; // @43
                result.push_back(value); // @44
            }
            p += 3; // @46
        }
        return result; // @48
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
