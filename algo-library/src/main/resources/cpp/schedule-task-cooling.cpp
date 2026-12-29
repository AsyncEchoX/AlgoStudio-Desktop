class Solution {
public:
    int leastInterval(const string& tasks, int n) { // @5
        if (int(tasks.size()) == 0) { // @6
            return 0; // @7
        }
        vector<int> freq = vector<int>(26); // @9
        for (char task : tasks) { // @10
            freq[static_cast<int>(task) - static_cast<int>('A')] += 1; // @11
        }
        priority_queue<int> ready = priority_queue<int>(); // @13
        for (int count : freq) { // @14
            if (count > 0) { // @15
                ready.push(count); // @16
            }
        }
        deque<vector<int>> cooling = deque<vector<int>>(); // @19
        int clock = 0; // @20
        while (int(ready.size()) > 0 || int(cooling.size()) > 0) { // @21
            if (int(ready.size()) == 0) { // @22
                clock = std::max(clock, cooling.front()[0]); // @23
            }
            while (int(cooling.size()) > 0 && cooling.front()[0] <= clock) { // @25
                vector<int> item = cooling.front(); // @26
                cooling.pop_front(); // @27
                ready.push(item[1]); // @28
            }
            int remain = ready.top() - 1; // @30
            ready.pop(); // @31
            clock += 1; // @32
            if (remain > 0) { // @33
                cooling.push_back(vector<int>{clock + n, remain}); // @34
            }
        }
        return clock; // @37
    }
};
%%
auto tasks = in.line();
auto n = in.num();
in.check(0 <= int(tasks.size()) && int(tasks.size()) <= 50, "tasks 长度应在 0 到 50 之间。"s);
for (char symbol : tasks) {
    in.check("ABCDEFGHIJKLMNOPQRSTUVWXYZ"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
in.check(0 <= n && n <= 50, "n 取值为 0 至 50。"s);
return s.leastInterval(tasks, n);
