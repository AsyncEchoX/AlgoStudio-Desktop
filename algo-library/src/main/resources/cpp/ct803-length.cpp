class Solution {
public:
    vector<string> findLongestSubarray(vector<string>& a) { // @5
        int n = int(a.size()); // @6
        int left = 0; // @7
        int best = 0; // @8
        vector<int> flag(n); // @9
        for (int i = 0; i < n; ++i) { // @10
            char ch = a[i][0]; // @11
            bool digit = ch >= '0' && ch <= '9'; // @12
            flag[i] = digit ? 1 : 0; // @13
        }
        int width = n - n % 2; // @15
        while (width > 0 && best == 0) { // @16
            int count = 0; // @17
            for (int j = 0; j < n; ++j) { // @18
                count += flag[j]; // @19
                if (j >= width) { // @20
                    count -= flag[j - width]; // @21
                }
                if (j + 1 >= width && count * 2 == width) { // @23
                    left = j + 1 - width; // @24
                    best = width; // @25
                    break; // @26
                }
            }
            width -= 2; // @29
        }
        return vector<string>(a.begin() + left, a.begin() + left + best); // @31
    }
};
%%
auto a=in.words();
in.check(a.size()<=32,"项目过多。");
for(auto& t:a)in.check(regex_match(t,regex("[a-zA-Z]{1,12}|[0-9]{1,12}")),"项目类型无效。");
return s.findLongestSubarray(a);
