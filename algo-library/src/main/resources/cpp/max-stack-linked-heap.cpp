class Solution {
public:
    vector<int> maxStack(vector<string>& ops) { // @5
        int n = int(ops.size()); // @6
        vector<int> before = vector<int>(n); // @7
        vector<int> after = vector<int>(n); // @8
        vector<int> values = vector<int>(n); // @9
        vector<bool> live = vector<bool>(n); // @10
        priority_queue<vector<int>, vector<vector<int>>, greater<vector<int>>> heap = priority_queue<vector<int>, vector<vector<int>>, greater<vector<int>>>(); // @11
        int top = -1; // @12
        int p = 0; // @13
        vector<int> result = vector<int>(); // @14
        while (p < n) { // @15
            string cmd = ops[p]; // @16
            if (cmd == "push"s) { // @17
                int x = stoi(ops[p + 1]); // @18
                values[p] = x; // @19
                before[p] = top; // @20
                after[p] = -1; // @21
                if (top >= 0) { // @22
                    after[top] = p; // @23
                }
                top = p; // @25
                live[p] = true; // @26
                heap.push(vector<int>{~x, -p}); // @27
                p += 2; // @28
                continue; // @29
            }
            int node = top; // @31
            if (cmd == "peekMax"s || cmd == "popMax"s) { // @32
                while (!bool(live[-heap.top()[1]])) { // @33
                    heap.pop(); // @34
                }
                node = -heap.top()[1]; // @36
                if (cmd == "popMax"s) { // @37
                    heap.pop(); // @38
                }
            }
            result.push_back(values[node]); // @41
            if (cmd == "pop"s || cmd == "popMax"s) { // @42
                live[node] = false; // @43
                int prev = before[node]; // @44
                int nxt = after[node]; // @45
                if (prev >= 0) { // @46
                    after[prev] = nxt; // @47
                }
                if (nxt >= 0) { // @49
                    before[nxt] = prev; // @50
                } else { // @51
                    top = prev; // @52
                }
            }
            p += 1; // @55
        }
        return result; // @57
    }
};
%%
auto ops = in.words();
in.check(int(ops.size()) <= 72, "最多给出 72 个指令及参数词项。"s);
int pIn = 0;
int sizeIn = 0;
while (pIn < int(ops.size())) {
    string cmdIn = ops[pIn];
    if (cmdIn == "push"s) {
        in.check(pIn + 1 < int(ops.size()), "push 缺少要入栈的值。"s);
        in.integer(ops[pIn + 1]);
        sizeIn += 1;
        pIn += 2;
    } else {
        in.check(sizeIn > 0 && (cmdIn == "pop"s || cmdIn == "top"s || cmdIn == "peekMax"s || cmdIn == "popMax"s), "请检查指令拼写和当前栈是否为空。"s);
        if (cmdIn == "pop"s || cmdIn == "popMax"s) {
            sizeIn -= 1;
        }
        pIn += 1;
    }
}
return s.maxStack(ops);
