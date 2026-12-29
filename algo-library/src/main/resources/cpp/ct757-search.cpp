class Solution {
public:
    int maximizeSweetness(const vector<int>& sweetness, int k) { // @5
        int n = int(sweetness.size()); // @6
        int groups = k + 1; // @7
        int all = 0; // @8
        for (int i = 0; i < n; ++i) { // @9
            all += sweetness[i]; // @10
        }
        int low = 0; // @12
        int high = all / groups; // @13
        while (low < high) { // @14
            int mid = (low + high + 1) / 2; // @15
            int count = 0; // @16
            int sum = 0; // @17
            for (int i = 0; i < n; ++i) { // @18
                sum += sweetness[i]; // @19
                if (sum >= mid) { // @20
                    ++count; // @21
                    sum = 0; // @22
                }
            }
            if (count >= groups) { // @25
                low = mid; // @26
            } else { // @27
                high = mid - 1; // @28
            }
        }
        return low; // @31
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,16);
for(int z:a) in.range(z,1,100000);
int b=in.range(in.num(),0,15);
in.range(b,0,int(a.size())-1);
return s.maximizeSweetness(a, b);
