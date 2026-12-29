class Solution {
public:
    vector<double> medianSlidingWindow(vector<int>& nums, int k) { // @5
        vector<int> window = vector<int>(); // @6
        vector<double> result = vector<double>(int(nums.size()) - k + 1); // @7
        for (int right = 0; right < int(nums.size()); ++right) { // @8
            if (right >= k) { // @9
                int old = lowerBound(window, nums[right - k]); // @10
                window.erase(window.begin() + old); // @11
            }
            int pos = lowerBound(window, nums[right]); // @13
            window.insert(window.begin() + pos, nums[right]); // @14
            if (right + 1 >= k) { // @15
                int first = window[(k - 1) / 2]; // @16
                int second = window[k / 2]; // @17
                result[right - k + 1] = (static_cast<long long>(first) + second) / 2.0; // @18
            }
        }
        return result; // @21
    }

    int lowerBound(vector<int>& window, int x) { // @24
        int low = 0; // @25
        int high = int(window.size()); // @26
        while (low < high) { // @27
            int mid = (low + high) / 2; // @28
            if (window[mid] < x) { // @29
                low = mid + 1; // @30
            } else { // @31
                high = mid; // @32
            }
        }
        return low; // @35
    }
};
%%
auto nums = in.ints();
auto k = in.num();
in.check(1 <= int(nums.size()) && int(nums.size()) <= 40, "nums 长度应在 1 到 40 之间。"s);
for (int item : nums) {
    in.check(-2147483648LL <= item && item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。"s);
}
in.check(1 <= k && k <= int(nums.size()), "请给出 1 和数组长度之间的窗口宽度。"s);
auto med=s.medianSlidingWindow(nums, k);
vector<string> valuesOut;
for(double xOut:med){
    ostringstream item;
    item << fixed << setprecision(1) << xOut;
    valuesOut.push_back(item.str());
}
return valuesOut;
