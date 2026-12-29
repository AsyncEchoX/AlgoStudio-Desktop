class Solution {
public:
    vector<int> largestDivisibleSubset(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> a = nums; // @7
        sort(a.begin(), a.end()); // @8
        vector<int> length(n); // @9
        vector<int> parent(n); // @10
        int end = 0; // @11
        for (int i = 0; i < n; ++i) { // @12
            length[i] = 1; // @13
            parent[i] = -1; // @14
            for (int j = 0; j < i; ++j) { // @15
                if (a[i] % a[j] == 0 && length[j] + 1 > length[i]) { // @16
                    length[i] = length[j] + 1; // @17
                    parent[i] = j; // @18
                }
            }
            if (length[i] > length[end]) { // @21
                end = i; // @22
            }
        }
        int size = length[end]; // @25
        vector<int> answer(size); // @26
        for (int i = size - 1; i >= 0; --i) { // @27
            answer[i] = a[end]; // @28
            end = parent[end]; // @29
        }
        return answer; // @31
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,12);
for(int z:a) in.range(z,1,2000000000);
in.check(set<int>(a.begin(),a.end()).size()==a.size(),"元素不能重复。");
return s.largestDivisibleSubset(a);
