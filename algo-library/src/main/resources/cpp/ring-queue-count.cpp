class Solution {
public:
    vector<string> simulate(int cap, vector<string>& ops) { // @5
        vector<int> buffer = vector<int>(cap); // @6
        int head = 0; // @7
        int size = 0; // @8
        vector<string> ans = vector<string>(); // @9
        int p = 0; // @10
        while (p < int(ops.size())) { // @11
            string cmd = ops[p]; // @12
            p += 1; // @13
            if (cmd == "enQueue"s) { // @14
                int value = stoi(ops[p]); // @15
                p += 1; // @16
                bool canAdd = size < cap; // @17
                if (canAdd) { // @18
                    int tail = (head + size) % cap; // @19
                    buffer[tail] = value; // @20
                    size += 1; // @21
                }
                ans.push_back(canAdd ? "true"s : "false"s); // @23
                continue; // @24
            }
            if (cmd == "deQueue"s) { // @26
                bool canTake = size > 0; // @27
                if (canTake) { // @28
                    head = (head + 1) % cap; // @29
                    size -= 1; // @30
                }
                ans.push_back(canTake ? "true"s : "false"s); // @32
                continue; // @33
            }
            if (cmd == "Front"s) { // @35
                ans.push_back(size == 0 ? "-1"s : to_string(buffer[head])); // @36
            }
            if (cmd == "Rear"s) { // @38
                ans.push_back(size == 0 ? "-1"s : to_string(buffer[(head + size - 1) % cap])); // @39
            }
            if (cmd == "isEmpty"s) { // @41
                ans.push_back(size == 0 ? "true"s : "false"s); // @42
            }
            if (cmd == "isFull"s) { // @44
                ans.push_back(size == cap ? "true"s : "false"s); // @45
            }
        }
        return ans; // @48
    }
};
%%
auto cap = in.num();
auto ops = in.words();
in.check(1 <= cap && cap <= 24, "cap 取值为 1 至 24。"s);
in.check(int(ops.size()) <= 64, "指令词元最多 64 个。"s);
int pIn = 0;
while (pIn < int(ops.size())) {
    string cmdIn = ops[pIn];
    pIn += 1;
    if (cmdIn == "enQueue"s) {
        in.check(pIn < int(ops.size()), "enQueue 后需要非负整数。"s);
        int argIn = in.integer(ops[pIn]);
        in.check(argIn >= 0, "元素应为非负整数。"s);
        pIn += 1;
    } else {
        in.check(cmdIn == "Front"s || cmdIn == "Rear"s || cmdIn == "deQueue"s || cmdIn == "isEmpty"s || cmdIn == "isFull"s, "请使用题面中的操作名称。"s);
    }
}
return s.simulate(cap, ops);
