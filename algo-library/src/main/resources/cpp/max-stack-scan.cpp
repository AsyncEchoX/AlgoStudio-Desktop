class Solution {
public:
    vector<int> maxStack(vector<string>& ops) { // @5
        vector<int> stack = vector<int>(); // @6
        vector<int> result = vector<int>(); // @7
        int p = 0; // @8
        while (p < int(ops.size())) { // @9
            string cmd = ops[p]; // @10
            if (cmd == "push"s) { // @11
                stack.push_back(stoi(ops[p + 1])); // @12
                p += 2; // @13
                continue; // @14
            }
            int pos = int(stack.size()) - 1; // @16
            if (cmd == "peekMax"s || cmd == "popMax"s) { // @17
                for (int i = int(stack.size()) - 2; i > -1; --i) { // @18
                    if (stack[i] > stack[pos]) { // @19
                        pos = i; // @20
                    }
                }
            }
            result.push_back(stack[pos]); // @24
            if (cmd == "pop"s || cmd == "popMax"s) { // @25
                stack.erase(stack.begin() + pos); // @26
            }
            p += 1; // @28
        }
        return result; // @30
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
