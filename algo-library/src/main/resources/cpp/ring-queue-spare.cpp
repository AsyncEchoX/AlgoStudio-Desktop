class Solution {
public:
    vector<string> simulate(int cap, vector<string>& ops) { // @5
        int length = cap + 1; // @6
        vector<int> buffer = vector<int>(length); // @7
        int head = 0; // @8
        int tail = 0; // @9
        vector<string> ans = vector<string>(); // @10
        int p = 0; // @11
        while (p < int(ops.size())) { // @12
            string cmd = ops[p]; // @13
            p += 1; // @14
            bool emptyNow = head == tail; // @15
            bool fullNow = (tail + 1) % length == head; // @16
            if (cmd == "enQueue"s) { // @17
                int x = stoi(ops[p]); // @18
                p += 1; // @19
                if (!fullNow) { // @20
                    buffer[tail] = x; // @21
                    tail = (tail + 1) % length; // @22
                }
                ans.push_back(fullNow ? "false"s : "true"s); // @24
            }
            if (cmd == "deQueue"s) { // @26
                if (!emptyNow) { // @27
                    head = (head + 1) % length; // @28
                }
                ans.push_back(emptyNow ? "false"s : "true"s); // @30
            }
            if (cmd == "Front"s) { // @32
                ans.push_back(emptyNow ? "-1"s : to_string(buffer[head])); // @33
            }
            if (cmd == "Rear"s) { // @35
                ans.push_back(emptyNow ? "-1"s : to_string(buffer[(tail + length - 1) % length])); // @36
            }
            if (cmd == "isEmpty"s) { // @38
                ans.push_back(emptyNow ? "true"s : "false"s); // @39
            }
            if (cmd == "isFull"s) { // @41
                ans.push_back(fullNow ? "true"s : "false"s); // @42
            }
        }
        return ans; // @45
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
