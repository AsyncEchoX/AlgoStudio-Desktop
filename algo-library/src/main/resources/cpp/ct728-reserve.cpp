class Solution {
public:
    vector<int> avoidFlood(vector<int>& rains) { // @5
        int n = int(rains.size()); // @6
        vector<int> out(n); // @7
        unordered_map<int,int> last; // @8
        for (int i = 0; i < n; ++i) { // @9
            int lake = rains[i]; // @10
            if (lake > 0) { // @11
                out[i] = -1; // @12
                if (last.contains(lake)) { // @13
                    int j = last[lake] + 1; // @14
                    while (j < i && out[j] != 0) { // @15
                        j += 1; // @16
                    }
                    if (j == i) { // @18
                        return {}; // @19
                    }
                    out[j] = lake; // @21
                }
                last[lake] = i; // @23
            }
        }
        for (int i = 0; i < n; ++i) { // @26
            if (out[i] == 0) { // @27
                out[i] = 1; // @28
            }
        }
        return out; // @31
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=24,"数据尺寸无效。");
for(int x:a) in.range(x,0,1000000000);
return s.avoidFlood(a);
