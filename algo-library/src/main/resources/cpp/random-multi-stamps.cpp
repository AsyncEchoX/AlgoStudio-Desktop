class Solution {
public:
    vector<string> simulate(vector<string>& ops) { // @5
        vector<int> values = vector<int>(); // @6
        vector<int> stamps = vector<int>(); // @7
        vector<string> result = vector<string>(); // @8
        for (int p = 0; p < int(ops.size()); p += 2) { // @9
            string cmd = ops[p]; // @10
            int x = stoi(ops[p + 1]); // @11
            if (cmd == "getRandom"s) { // @12
                result.push_back(to_string(values[x])); // @13
                continue; // @14
            }
            int latest = -1; // @16
            for (int i = 0; i < int(values.size()); ++i) { // @17
                if (values[i] == x && (latest < 0 || stamps[i] > stamps[latest])) { // @18
                    latest = i; // @19
                }
            }
            if (cmd == "insert"s) { // @22
                values.push_back(x); // @23
                stamps.push_back(p); // @24
                result.push_back(latest < 0 ? "true"s : "false"s); // @25
            } else { // @26
                if (latest >= 0) { // @27
                    values[latest] = values.back(); // @28
                    stamps[latest] = stamps.back(); // @29
                    values.pop_back(); // @30
                    stamps.pop_back(); // @31
                }
                result.push_back(latest >= 0 ? "true"s : "false"s); // @33
            }
        }
        return result; // @36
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
