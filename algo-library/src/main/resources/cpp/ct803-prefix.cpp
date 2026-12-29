class Solution {
public:
    vector<string> findLongestSubarray(vector<string>& a) { // @5
        int n = int(a.size()); // @6
        int left = 0; // @7
        int best = 0; // @8
        vector<int> first(2 * n + 1); // @9
        fill(first.begin(), first.end(), -1); // @10
        int key = n; // @11
        first[key] = 0; // @12
        for (int i = 0; i < n; ++i) { // @13
            char ch = a[i][0]; // @14
            bool digit = ch >= '0' && ch <= '9'; // @15
            key += digit ? -1 : 1; // @16
            if (first[key] < 0) { // @17
                first[key] = i + 1; // @18
            }
            else { // @20
                int width = i + 1 - first[key]; // @21
                if (width > best) { // @22
                    left = first[key]; // @23
                    best = width; // @24
                }
            }
        }
        return vector<string>(a.begin() + left, a.begin() + left + best); // @28
    }
};
%%
auto a=in.words();
in.check(a.size()<=32,"项目过多。");
for(auto& t:a)in.check(regex_match(t,regex("[a-zA-Z]{1,12}|[0-9]{1,12}")),"项目类型无效。");
return s.findLongestSubarray(a);
