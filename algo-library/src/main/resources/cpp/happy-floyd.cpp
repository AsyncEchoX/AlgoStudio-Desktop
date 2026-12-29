class Solution {
public:
    bool isHappy(int n) { // @5
        int slow = n; // @6
        int fast = n; // @7
        while (true) { // @8
            slow = nextNumber(slow); // @9
            fast = nextNumber(fast); // @10
            fast = nextNumber(fast); // @11
            if (slow == fast) { // @12
                return slow == 1; // @13
            }
        }
    }

    int nextNumber(int n) { // @18
        int total = 0; // @19
        while (n > 0) { // @20
            int digitValue = n % 10; // @21
            total += digitValue * digitValue; // @22
            n = n / 10; // @23
        }
        return total; // @25
    }
};
%%
auto n = in.num();
in.check(1 <= n && n <= 2147483647, "n 取值为 1 至 2147483647。"s);
return s.isHappy(n);
