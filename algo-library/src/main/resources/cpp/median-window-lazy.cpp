class Solution {
public:
    vector<double> medianSlidingWindow(vector<int>& nums, int k) { // @5
        priority_queue<int> low = priority_queue<int>(); // @6
        priority_queue<int, vector<int>, greater<int>> high = priority_queue<int, vector<int>, greater<int>>(); // @7
        unordered_map<int, int> retiredLow = unordered_map<int, int>(); // @8
        unordered_map<int, int> retiredHigh = unordered_map<int, int>(); // @9
        int small = 0; // @10
        int large = 0; // @11
        vector<double> result = vector<double>(int(nums.size()) - k + 1); // @12
        for (int right = 0; right < int(nums.size()); ++right) { // @13
            int x = nums[right]; // @14
            if (small == 0 || x <= low.top()) { // @15
                low.push(x); // @16
                small += 1; // @17
            } else { // @18
                high.push(x); // @19
                large += 1; // @20
            }
            if (right >= k) { // @22
                int drop = nums[right - k]; // @23
                if (drop <= low.top()) { // @24
                    small -= 1; // @25
                    retiredLow[drop] = (retiredLow.contains(drop) ? retiredLow.at(drop) : 0) + 1; // @26
                } else { // @27
                    large -= 1; // @28
                    retiredHigh[drop] = (retiredHigh.contains(drop) ? retiredHigh.at(drop) : 0) + 1; // @29
                }
                pruneLow(low, retiredLow); // @31
                pruneHigh(high, retiredHigh); // @32
            }
            if (small > large + 1) { // @34
                high.push(low.top()); // @35
                low.pop(); // @36
                small -= 1; // @37
                large += 1; // @38
                pruneLow(low, retiredLow); // @39
            }
            if (small < large) { // @41
                low.push(high.top()); // @42
                high.pop(); // @43
                small += 1; // @44
                large -= 1; // @45
                pruneHigh(high, retiredHigh); // @46
            }
            if (int(low.size()) + int(high.size()) > 2 * k) { // @48
                priority_queue<int> freshLow = priority_queue<int>(); // @49
                priority_queue<int, vector<int>, greater<int>> freshHigh = priority_queue<int, vector<int>, greater<int>>(); // @50
                while (int(low.size()) > 0) { // @51
                    pruneLow(low, retiredLow); // @52
                    if (int(low.size()) > 0) { // @53
                        freshLow.push(low.top()); // @54
                        low.pop(); // @55
                    }
                }
                while (int(high.size()) > 0) { // @58
                    pruneHigh(high, retiredHigh); // @59
                    if (int(high.size()) > 0) { // @60
                        freshHigh.push(high.top()); // @61
                        high.pop(); // @62
                    }
                }
                low = freshLow; // @65
                high = freshHigh; // @66
            }
            if (right + 1 >= k) { // @68
                int value = k % 2 == 1 ? low.top() : high.top(); // @69
                result[right - k + 1] = (static_cast<long long>(low.top()) + value) / 2.0; // @70
            }
        }
        return result; // @73
    }

    void pruneLow(priority_queue<int>& heap, unordered_map<int, int>& retire) { // @76
        while (int(heap.size()) > 0 && (retire.contains(heap.top()) ? retire.at(heap.top()) : 0) > 0) { // @77
            int x = heap.top(); // @78
            heap.pop(); // @79
            retire[x] -= 1; // @80
            if (retire[x] == 0) { // @81
                retire.erase(x); // @82
            }
        }
        return; // @85
    }

    void pruneHigh(priority_queue<int, vector<int>, greater<int>>& heap, unordered_map<int, int>& retire) { // @88
        while (int(heap.size()) > 0 && (retire.contains(heap.top()) ? retire.at(heap.top()) : 0) > 0) { // @89
            int x = heap.top(); // @90
            heap.pop(); // @91
            retire[x] -= 1; // @92
            if (retire[x] == 0) { // @93
                retire.erase(x); // @94
            }
        }
        return; // @97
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
