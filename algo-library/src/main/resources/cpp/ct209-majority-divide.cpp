class Solution {
public:
    int majorityElement(vector<int>& a) { // @5
        int answer = choose(a, 0, int(a.size())); // @6
        return answer; // @7
    }
    int choose(vector<int>& a, int lo, int hi) { // @9
        if (hi - lo == 1) { // @10
            return a[lo]; // @11
        }
        int mid = lo + (hi - lo) / 2; // @13
        int x = choose(a, lo, mid); // @14
        int y = choose(a, mid, hi); // @15
        if (x == y) { // @16
            return x; // @17
        }
        int cx = 0, cy = 0; // @19
        for (int i = lo; i < hi; i++) { // @20
            cx += a[i] == x ? 1 : 0; // @21
            cy += a[i] == y ? 1 : 0; // @22
        }
        return cx >= cy ? x : y; // @24
    }
};
%%
auto a = in.ints();
unordered_map<int, int> freq;
bool valid = false;
for (int x : a) if (++freq[x] > int(a.size()) / 2) valid = true;
in.check(valid, "输入中必须有一个数字出现次数严格超过一半");
return s.majorityElement(a);
