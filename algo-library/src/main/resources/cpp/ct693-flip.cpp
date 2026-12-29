class Solution {
public:
    vector<int> constructArray(int n, int k) { // @5
        vector<int> out(n); // @6
        for (int i = 0; i < n; ++i) { // @7
            out[i] = i + 1; // @8
        }
        for (int i = 1; i < k; ++i) { // @10
            int left = i; // @11
            int right = n - 1; // @12
            while (left < right) { // @13
                int temp = out[left]; // @14
                out[left] = out[right]; // @15
                out[right] = temp; // @16
                left += 1; // @17
                right -= 1; // @18
            }
        }
        return out; // @21
    }
};
%%
int n=in.range(in.num(),2,30);
int k=in.range(in.num(),1,29);
in.check(k < n,"不同差值数量必须小于排列长度。");
return s.constructArray(n,k);
