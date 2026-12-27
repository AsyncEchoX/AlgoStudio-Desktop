class Solution {
public:
    class MedianFinder { // @5
        priority_queue<int> low; // @6 低半区用大根堆，堆顶是较小一半中的最大值
        priority_queue<int, vector<int>, greater<int>> high; // @7 高半区用小根堆，堆顶是较大一半中的最小值
    public:
        void addNum(int num) { // @9
            if (low.empty() || num <= low.top()) { // @10
                low.push(num); // @11
            } else { // @12
                high.push(num); // @13
            }
            if (low.size() > high.size() + 1) { // @15
                high.push(low.top()); low.pop(); // @16 将低半区中最大的数移到高半区
            } else if (high.size() > low.size()) { // @17
                low.push(high.top()); high.pop(); // @18 将高半区中最小的数移到低半区
            }
        }
        double findMedian() const { // @22
            if (low.size() > high.size()) { // @23
                return low.top(); // @24
            }
            return (1LL * low.top() + high.top()) / 2.0; // @26 先扩展为 64 位，再相加并做浮点除法
        }
    };

    vector<double> medians(const vector<int>& nums) { // @30
        MedianFinder finder; // @31
        vector<double> ans; // @32
        for (int i = 0; i < int(nums.size()); ++i) { // @33
            finder.addNum(nums[i]); // @34
            double median = finder.findMedian(); // @35
            ans.push_back(median); // @36
        }
        return ans; // @38
    }
};
%%
return s.medians(in.ints());
