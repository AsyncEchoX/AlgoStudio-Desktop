class Solution {
public:
    int majorityElement(vector<int>& a) { // @5
        int mid = int(a.size()) / 2; // @6
        sort(a.begin(), a.end()); // @7
        return a[mid]; // @8
    }
};
%%
auto a = in.ints();
unordered_map<int, int> freq;
bool valid = false;
for (int x : a) if (++freq[x] > int(a.size()) / 2) valid = true;
in.check(valid, "输入中必须有一个数字出现次数严格超过一半");
return s.majorityElement(a);
