class Solution {
public:
    vector<string> simulate(vector<string>& ops) { // @5
        deque<int> queue = deque<int>(); // @6
        vector<string> ans = vector<string>(); // @7
        int i = 0; // @8
        while (i < int(ops.size())) { // @9
            string cmd = ops[i]; // @10
            i += 1; // @11
            if (cmd == "push"s) { // @12
                queue.push_back(stoi(ops[i])); // @13
                i += 1; // @14
                continue; // @15
            }
            if (cmd == "empty"s) { // @17
                ans.push_back(int(queue.size()) == 0 ? "true"s : "false"s); // @18
                continue; // @19
            }
            int count = int(queue.size()) - 1; // @21
            for (int j = 0; j < count; ++j) { // @22
                int first = queue.front(); // @23
                queue.pop_front(); // @24
                queue.push_back(first); // @25
            }
            int top = queue.front(); // @27
            queue.pop_front(); // @28
            ans.push_back(to_string(top)); // @29
            if (cmd == "top"s) { // @30
                queue.push_back(top); // @31
            }
        }
        return ans; // @34
    }
};
%%
auto ops = in.words();
in.check(int(ops.size()) <= 64, "最多 64 个指令词元。"s);
int size = 0;
int indexIn = 0;
while (indexIn < int(ops.size())) {
    string cmd = ops[indexIn];
    if (cmd == "push"s) {
        indexIn += 1;
        in.check(indexIn < int(ops.size()), "push 后需要一个整数。"s);
        in.integer(ops[indexIn]);
        size += 1;
    } else {
        if (cmd == "pop"s || cmd == "top"s) {
            in.check(size > 0, "栈为空时不能执行 pop 或 top。"s);
            if (cmd == "pop"s) {
                size -= 1;
            }
        } else {
            in.check(cmd == "empty"s, "仅接受 push、top、pop 和 empty。"s);
        }
    }
    indexIn += 1;
}
return s.simulate(ops);
