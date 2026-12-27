class Solution {
public:
    void swap(vector<int>& a, int i, int j) { // @5 按引用交换两个下标位置的值
        int tmp = a[i]; // @6
        a[i] = a[j]; // @7
        a[j] = tmp; // @8
    }

    void sortColors(vector<int>& nums) { // @11
        int zero = 0, i = 0, two = int(nums.size()); // @12
        while (i < two) { // @13
            if (nums[i] == 0) { // @14
                if (zero != i) { // @15
                    swap(nums, zero, i); // @16
                }
                ++zero; // @18
                ++i; // @19
            } else if (nums[i] == 2) { // @20
                --two; // @21
                if (i != two) { // @22
                    swap(nums, i, two); // @23
                }
            } else { // @25
                ++i; // @26
            }
        }
        return; // @29
    }
};
%%
auto a = in.ints();
for (int x : a) in.range(x, 0, 2);
s.sortColors(a);
return a;
