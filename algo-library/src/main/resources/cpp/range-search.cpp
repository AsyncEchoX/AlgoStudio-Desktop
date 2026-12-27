class Solution {
public:
    vector<int> searchRange(const vector<int>& a, int target) { // @5
        int first = bound(a, target, false); // @6
        int after = bound(a, target, true); // @7
        return first == after ? vector<int>{-1, -1} : vector<int>{first, after - 1}; // @8
    }

private:
    int bound(const vector<int>& a, int target, bool upper) { // @11
        int left = 0, right = int(a.size()); // @12
        while (left < right) { // @13
            int mid = left + (right - left) / 2; // @14
            bool skip = a[mid] < target || (upper && a[mid] == target); // @15
            if (skip) left = mid + 1; else right = mid; // @16
        }
        return left; // @18
    }
};
%%
auto a = in.ints();
in.check(is_sorted(a.begin(), a.end()), "二分需要非递减数组");
return s.searchRange(a, in.num());
