class Solution {
public:
    vector<int> maxQueue(vector<string>& ops) { // @5
        deque<int> queue = deque<int>(); // @6
        deque<int> candidates = deque<int>(); // @7
        vector<int> ans = vector<int>(); // @8
        int i = 0; // @9
        while (i < int(ops.size())) { // @10
            string cmd = ops[i]; // @11
            i += 1; // @12
            if (cmd == "push_back"s) { // @13
                int x = stoi(ops[i]); // @14
                i += 1; // @15
                queue.push_back(x); // @16
                while (int(candidates.size()) > 0 && candidates.back() < x) { // @17
                    candidates.pop_back(); // @18
                }
                candidates.push_back(x); // @20
                continue; // @21
            }
            if (int(queue.size()) == 0) { // @23
                ans.push_back(-1); // @24
                continue; // @25
            }
            if (cmd == "max_value"s) { // @27
                ans.push_back(candidates.front()); // @28
            } else { // @29
                int head = queue.front(); // @30
                queue.pop_front(); // @31
                if (head == candidates.front()) { // @32
                    candidates.pop_front(); // @33
                }
                ans.push_back(head); // @35
            }
        }
        return ans; // @38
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
