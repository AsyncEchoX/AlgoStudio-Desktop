class Solution {
public:
    vector<int> frequencyStack(vector<string>& ops) { // @5
        unordered_map<int, int> freq = unordered_map<int, int>(); // @6
        priority_queue<vector<int>, vector<vector<int>>, greater<vector<int>>> heap = priority_queue<vector<int>, vector<vector<int>>, greater<vector<int>>>(); // @7
        vector<int> result = vector<int>(); // @8
        int p = 0; // @9
        while (p < int(ops.size())) { // @10
            if (ops[p] == "push"s) { // @11
                int value = stoi(ops[p + 1]); // @12
                int count = (freq.contains(value) ? freq.at(value) : 0) + 1; // @13
                freq[value] = count; // @14
                heap.push(vector<int>{-count, -p, value}); // @15
                p += 2; // @16
            } else { // @17
                vector<int> entry = heap.top(); // @18
                heap.pop(); // @19
                int value = entry[2]; // @20
                freq[value] -= 1; // @21
                result.push_back(value); // @22
                p += 1; // @23
            }
        }
        return result; // @26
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
