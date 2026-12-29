class Solution {
public:
    vector<string> simulate(vector<string>& ops) { // @5
        unordered_map<int, vector<int>> positions = unordered_map<int, vector<int>>(); // @6
        vector<int> values = vector<int>(); // @7
        vector<int> offsets = vector<int>(); // @8
        vector<string> result = vector<string>(); // @9
        for (int p = 0; p < int(ops.size()); p += 2) { // @10
            string cmd = ops[p]; // @11
            int x = stoi(ops[p + 1]); // @12
            if (cmd == "getRandom"s) { // @13
                result.push_back(to_string(values[x])); // @14
                continue; // @15
            }
            bool exists = positions.contains(x); // @17
            if (cmd == "insert"s) { // @18
                if (!exists) { // @19
                    positions[x] = vector<int>(); // @20
                }
                offsets.push_back(int(positions[x].size())); // @22
                positions[x].push_back(int(values.size())); // @23
                values.push_back(x); // @24
                result.push_back(exists ? "false"s : "true"s); // @25
            } else { // @26
                if (exists) { // @27
                    int hole = positions[x].back(); // @28
                    positions[x].pop_back(); // @29
                    if (hole != int(values.size()) - 1) { // @30
                        int moved = values.back(); // @31
                        int slot = offsets.back(); // @32
                        values[hole] = moved; // @33
                        offsets[hole] = slot; // @34
                        positions[moved][slot] = hole; // @35
                    }
                    values.pop_back(); // @37
                    offsets.pop_back(); // @38
                    if (int(positions[x].size()) == 0) { // @39
                        positions.erase(x); // @40
                    }
                }
                result.push_back(exists ? "true"s : "false"s); // @43
            }
        }
        return result; // @46
    }
};
%%
auto ops = in.words();
in.check(int(ops.size()) % 2 == 0 && int(ops.size()) <= 72, "每次请给指令和一个整数，至多 36 次。"s);
unordered_map<int, int> freqIn = unordered_map<int, int>();
int sizeIn = 0;
for (int pIn = 0; pIn < int(ops.size()); pIn += 2) {
    string cmdIn = ops[pIn];
    int valIn = in.integer(ops[pIn + 1]);
    if (cmdIn == "insert"s) {
        freqIn[valIn] = (freqIn.contains(valIn) ? freqIn.at(valIn) : 0) + 1;
        sizeIn += 1;
    } else {
        if (cmdIn == "remove"s) {
            if ((freqIn.contains(valIn) ? freqIn.at(valIn) : 0) > 0) {
                freqIn[valIn] -= 1;
                sizeIn -= 1;
            }
        } else {
            in.check(cmdIn == "getRandom"s && (0 <= valIn && valIn < sizeIn), "查询时请给出当前有效的抽样下标。"s);
        }
    }
}
return s.simulate(ops);
