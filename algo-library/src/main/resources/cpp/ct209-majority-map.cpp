class Solution {
public:
    int majorityElement(vector<int>& a) { // @5
        unordered_map<int,int> count; // @6
        for (int i = 0; i < int(a.size()); i++) { // @7
            int x = a[i]; // @8
            int freq = count[x] + 1; // @9
            count[x] = freq; // @10
            if (freq > int(a.size()) / 2) { // @11
                return x; // @12
            }
        }
        throw invalid_argument("不存在多数元素"); // @15
    }
};
%%
auto a = in.ints();
unordered_map<int, int> freq;
bool valid = false;
for (int x : a) if (++freq[x] > int(a.size()) / 2) valid = true;
in.check(valid, "输入中必须有一个数字出现次数严格超过一半");
return s.majorityElement(a);
