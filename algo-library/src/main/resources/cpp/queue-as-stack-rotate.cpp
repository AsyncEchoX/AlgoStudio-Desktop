class Solution {
public:
    vector<string> simulate(vector<string>& ops) { // @5
        deque<int> queue = deque<int>(); // @6
        vector<string> ans = vector<string>(); // @7
        int i = 0; // @8
        while (i < int(ops.size())) { // @9
            string cmd = ops[i]; // @10
            if (cmd == "push"s) { // @11
                i += 1; // @12
                int old = int(queue.size()); // @13
                queue.push_back(stoi(ops[i])); // @14
                for (int j = 0; j < old; ++j) { // @15
                    int value = queue.front(); // @16
                    queue.pop_front(); // @17
                    queue.push_back(value); // @18
                }
            } else { // @20
                if (cmd == "empty"s) { // @21
                    ans.push_back(int(queue.size()) == 0 ? "true"s : "false"s); // @22
                } else { // @23
                    ans.push_back(to_string(queue.front())); // @24
                    if (cmd == "pop"s) { // @25
                        queue.pop_front(); // @26
                    }
                }
            }
            i += 1; // @30
        }
        return ans; // @32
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
