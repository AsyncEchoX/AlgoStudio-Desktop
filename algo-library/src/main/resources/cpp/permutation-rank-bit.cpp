class Solution {
public:
    string getPermutation(int n, int k) { // @5
        vector<int> bit = vector<int>(n + 1); // @6
        int ways = 1; // @7
        for (int i = 1; i < n + 1; ++i) { // @8
            bit[i] = i & -i; // @9
            ways *= i; // @10
        }
        int index = k - 1; // @12
        string answer = string(); // @13
        for (int remain = n; remain > 0; --remain) { // @14
            ways = ways / remain; // @15
            int skip = index / ways; // @16
            index %= ways; // @17
            int pos = 0; // @18
            int step = 1; // @19
            while (step * 2 <= n) { // @20
                step *= 2; // @21
            }
            while (step > 0) { // @23
                int nxt = pos + step; // @24
                if (nxt <= n && bit[nxt] <= skip) { // @25
                    skip -= bit[nxt]; // @26
                    pos = nxt; // @27
                }
                step = step / 2; // @29
            }
            int value = pos + 1; // @31
            answer.push_back(char(48 + value)); // @32
            while (value <= n) { // @33
                bit[value] -= 1; // @34
                value += value & -value; // @35
            }
        }
        return answer; // @38
    }
};
%%
auto n = in.num();
auto k = in.num();
in.check(1 <= n && n <= 9, "n 取值为 1 至 9。"s);
int perms = 1;
for (int z = 1; z < n + 1; ++z) {
    perms *= z;
}
in.check(1 <= k && k <= perms, "k 必须介于 1 与 n 的阶乘之间。"s);
return s.getPermutation(n, k);
