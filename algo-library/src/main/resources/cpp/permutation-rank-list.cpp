class Solution {
public:
    string getPermutation(int n, int k) { // @5
        vector<int> choices = vector<int>(); // @6
        int size = 1; // @7
        for (int d = 1; d < n + 1; ++d) { // @8
            choices.push_back(d); // @9
            size *= d; // @10
        }
        string answer = string(); // @12
        k -= 1; // @13
        while (int(choices.size()) > 0) { // @14
            size = size / int(choices.size()); // @15
            int pos = k / size; // @16
            answer.push_back(char(48 + choices[pos])); // @17
            choices.erase(choices.begin() + pos); // @18
            k %= size; // @19
        }
        return answer; // @21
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
