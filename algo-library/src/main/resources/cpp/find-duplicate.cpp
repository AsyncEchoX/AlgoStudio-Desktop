class Solution {
public:
    int findDuplicate(const vector<int>& nums) { // @5
        int slow = 0, fast = 0; // @6
        do { // @7
            slow = nums[slow]; // @8
            fast = nums[nums[fast]]; // @9
        } while (slow != fast); // @10
        slow = 0; // @11
        while (slow != fast) { // @12
            slow = nums[slow]; // @13
            fast = nums[fast]; // @14
        }
        return slow; // @16
    }
};
%%
auto a = in.ints();
in.check(a.size() >= 2, "至少需要两个数");
vector<int> counts(a.size());
int repeated = 0;
for (int x : a) {
    in.range(x, 1, int(a.size()) - 1);
    if (++counts[x] == 2) ++repeated;
}
in.check(repeated == 1, "须恰好有一种数值重复，可以重复两次以上");
return s.findDuplicate(a);
