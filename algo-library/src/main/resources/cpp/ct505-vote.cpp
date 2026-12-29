class Solution {
public:
    vector<int> majorityElement(vector<int>& nums) { // @5
        int first = 0, second = 1; // @6
        int a = 0, b = 0; // @7
        for (int i = 0; i < int(nums.size()); ++i) { // @8
            int x = nums[i]; // @9
            if (x == first) { // @10
                ++a; // @11
            } else if (x == second) { // @12
                ++b; // @13
            } else if (a == 0) { // @14
                first = x; // @15
                a = 1; // @16
            } else if (b == 0) { // @17
                second = x; // @18
                b = 1; // @19
            } else { // @20
                --a; // @21
                --b; // @22
            }
        }
        a = b = 0; // @25
        for (int i = 0; i < int(nums.size()); ++i) { // @26
            int x = nums[i]; // @27
            if (x == first) { // @28
                ++a; // @29
            } else if (x == second) { // @30
                ++b; // @31
            }
        }
        vector<int> out; // @34
        if (a > int(nums.size()) / 3) { // @35
            out.push_back(first); // @36
        }
        if (b > int(nums.size()) / 3) { // @38
            out.push_back(second); // @39
        }
        sort(out.begin(), out.end()); // @41
        return out; // @42
    }
};
%%
auto a = in.ints();
in.check(int(a.size()) > 0, "数组不能为空。");
return s.majorityElement(a);
