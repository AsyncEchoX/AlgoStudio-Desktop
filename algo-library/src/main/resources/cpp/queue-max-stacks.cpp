class Solution {
public:
    vector<int> maxQueue(vector<string>& ops) { // @5
        vector<vector<int>> inStack = vector<vector<int>>(); // @6
        vector<vector<int>> outStack = vector<vector<int>>(); // @7
        vector<int> ans = vector<int>(); // @8
        int i = 0; // @9
        while (i < int(ops.size())) { // @10
            string cmd = ops[i]; // @11
            i += 1; // @12
            if (cmd == "push_back"s) { // @13
                int x = stoi(ops[i]); // @14
                i += 1; // @15
                int bestIn = int(inStack.size()) == 0 ? x : std::max(x, inStack.back()[1]); // @16
                inStack.push_back(vector<int>{x, bestIn}); // @17
                continue; // @18
            }
            if (int(inStack.size()) == 0 && int(outStack.size()) == 0) { // @20
                ans.push_back(-1); // @21
                continue; // @22
            }
            if (cmd == "pop_front"s) { // @24
                if (int(outStack.size()) == 0) { // @25
                    while (int(inStack.size()) > 0) { // @26
                        int value = inStack.back()[0]; // @27
                        inStack.pop_back(); // @28
                        int bestOut = int(outStack.size()) == 0 ? value : std::max(value, outStack.back()[1]); // @29
                        outStack.push_back(vector<int>{value, bestOut}); // @30
                    }
                }
                ans.push_back(outStack.back()[0]); // @33
                outStack.pop_back(); // @34
                continue; // @35
            }
            if (int(outStack.size()) == 0) { // @37
                ans.push_back(inStack.back()[1]); // @38
            } else { // @39
                int best = outStack.back()[1]; // @40
                if (int(inStack.size()) > 0) { // @41
                    best = std::max(best, inStack.back()[1]); // @42
                }
                ans.push_back(best); // @44
            }
        }
        return ans; // @47
    }
};
%%
auto ops = in.words();
in.check(int(ops.size()) <= 72, "指令和参数合计至多 72 项。"s);
int posIn = 0;
while (posIn < int(ops.size())) {
    string codeIn = ops[posIn];
    if (codeIn == "push_back"s) {
        in.check(posIn + 1 < int(ops.size()), "push_back 后面需要一个整数。"s);
        int addedIn = in.integer(ops[posIn + 1]);
        in.check(-1000000 <= addedIn && addedIn <= 1000000, "入队值的绝对值不能超过一百万。"s);
        posIn += 2;
    } else {
        in.check(codeIn == "pop_front"s || codeIn == "max_value"s, "请检查队列操作名称。"s);
        posIn += 1;
    }
}
return s.maxQueue(ops);
