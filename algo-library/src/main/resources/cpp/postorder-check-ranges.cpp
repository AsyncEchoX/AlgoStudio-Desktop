class Solution {
public:
    bool verifyPostorder(vector<int>& order) { // @5
        bool ok = validRange(order, 0, int(order.size())); // @6
        return ok; // @7
    }

    bool validRange(vector<int>& order, int left, int right) { // @10
        if (right - left <= 1) { // @11
            return true; // @12
        }
        int root = order[right - 1]; // @14
        int mid = left; // @15
        while (mid < right - 1 && order[mid] < root) { // @16
            mid += 1; // @17
        }
        for (int i = mid; i < right - 1; ++i) { // @19
            if (order[i] < root) { // @20
                return false; // @21
            }
        }
        bool ok = validRange(order, left, mid); // @24
        if (!ok) { // @25
            return false; // @26
        }
        ok = validRange(order, mid, right - 1); // @28
        return ok; // @29
    }
};
%%
auto order = in.ints();
in.check(int(order.size()) <= 48, "最多输入 48 项。"s);
unordered_set<int> distinctIn = unordered_set<int>();
for (int xIn : order) {
    distinctIn.insert(xIn);
}
in.check(int(distinctIn.size()) == int(order.size()), "序列中的值不能重复。"s);
return s.verifyPostorder(order);
