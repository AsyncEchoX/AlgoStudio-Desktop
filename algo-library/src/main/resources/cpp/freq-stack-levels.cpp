class Solution {
public:
    vector<int> frequencyStack(vector<string>& ops) { // @5
        unordered_map<int, int> freq = unordered_map<int, int>(); // @6
        vector<vector<int>> levels = vector<vector<int>>(); // @7
        levels.push_back(vector<int>()); // @8
        vector<int> result = vector<int>(); // @9
        int p = 0; // @10
        while (p < int(ops.size())) { // @11
            if (ops[p] == "push"s) { // @12
                int value = stoi(ops[p + 1]); // @13
                int count = (freq.contains(value) ? freq.at(value) : 0) + 1; // @14
                freq[value] = count; // @15
                if (count == int(levels.size())) { // @16
                    levels.push_back(vector<int>()); // @17
                }
                levels[count].push_back(value); // @19
                p += 2; // @20
            } else { // @21
                int top = int(levels.size()) - 1; // @22
                int value = levels[top].back(); // @23
                levels[top].pop_back(); // @24
                if (int(levels[top].size()) == 0) { // @25
                    levels.pop_back(); // @26
                }
                freq[value] -= 1; // @28
                result.push_back(value); // @29
                p += 1; // @30
            }
        }
        return result; // @33
    }
};
%%
auto ops = in.words();
in.check(int(ops.size()) <= 72, "最多输入 72 个指令及参数词项。"s);
int sizeIn = 0;
int pIn = 0;
while (pIn < int(ops.size())) {
    if (ops[pIn] == "push"s) {
        in.check(pIn + 1 < int(ops.size()), "push 缺少整数。"s);
        in.integer(ops[pIn + 1]);
        sizeIn += 1;
        pIn += 2;
    } else {
        in.check(ops[pIn] == "pop"s && sizeIn > 0, "只可对非空栈执行 pop。"s);
        pIn += 1;
        sizeIn -= 1;
    }
}
return s.frequencyStack(ops);
