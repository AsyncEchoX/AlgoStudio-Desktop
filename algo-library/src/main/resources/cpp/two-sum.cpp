class Solution {
public:
    vector<int> twoSum(const vector<int>& a, int target) { // @5
        unordered_map<long long, int> first; // @6
        for (int i = 0; i < int(a.size()); ++i) { // @7
            long long need = 1LL * target - a[i]; // @8
            auto j = first.find(need); // @9 使用迭代器查找，不插入尚未出现的补数
            if (j != first.end()) { // @10 找到过需要的补数，读取已存的下标
                return {j->second, i}; // @11
            }
            first.try_emplace(a[i], i); // @13
        }
        return {}; // @15
    }
};
%%
auto a = in.ints();
return s.twoSum(a, in.num());
