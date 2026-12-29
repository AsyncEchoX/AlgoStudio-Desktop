class Solution {
public:
    vector<int> heapSort(vector<int>& nums) { // @5
        for (int i = 1; i < int(nums.size()); ++i) { // @6
            int child = i; // @7
            while (child > 0) { // @8
                int parent = (child - 1) / 2; // @9
                if (nums[parent] >= nums[child]) { // @10
                    break; // @11
                }
                int temp = nums[child]; // @13
                nums[child] = nums[parent]; // @14
                nums[parent] = temp; // @15
                child = parent; // @16
            }
        }
        for (int end = int(nums.size()) - 1; end > 0; --end) { // @19
            int top = nums[0]; // @20
            nums[0] = nums[end]; // @21
            nums[end] = top; // @22
            int root = 0; // @23
            while (root * 2 + 1 < end) { // @24
                int child = root * 2 + 1; // @25
                if (child + 1 < end && nums[child + 1] > nums[child]) { // @26
                    child += 1; // @27
                }
                if (nums[root] >= nums[child]) { // @29
                    break; // @30
                }
                int value = nums[root]; // @32
                nums[root] = nums[child]; // @33
                nums[child] = value; // @34
                root = child; // @35
            }
        }
        return nums; // @38
    }
};
%%
auto nums = in.ints();
return s.heapSort(nums);
