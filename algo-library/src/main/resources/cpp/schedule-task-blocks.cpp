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
        int maximum = 0; // @13
        int kinds = 0; // @14
        for (int count : freq) { // @15
            if (count > maximum) { // @16
                maximum = count; // @17
                kinds = 1; // @18
            } else { // @19
                if (count == maximum) { // @20
                    kinds += 1; // @21
                }
            }
        }
        int span = (maximum - 1) * (n + 1) + kinds; // @25
        return std::max(int(tasks.size()), span); // @26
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
