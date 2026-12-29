class Solution {
public:
    bool isHappy(int n) { // @5
        unordered_set<int> seen = unordered_set<int>(); // @6
        while (n != 1 && !seen.contains(n)) { // @7
            seen.insert(n); // @8
            n = nextNumber(n); // @9
        }
        return n == 1; // @11
    }

    int nextNumber(int n) { // @14
        int total = 0; // @15
        while (n > 0) { // @16
            int digitValue = n % 10; // @17
            total += digitValue * digitValue; // @18
            n = n / 10; // @19
        }
        return total; // @21
    }
};
%%
auto n = in.num();
in.check(1 <= n && n <= 2147483647, "n 取值为 1 至 2147483647。"s);
return s.isHappy(n);
