class Solution {
public:
    vector<int> avoidFlood(vector<int>& rains) { // @5
        int n = int(rains.size()); // @6
        vector<int> out(n); // @7
        unordered_map<int,int> last; // @8
        vector<int> next(n); // @9
        for (int i = n - 1; i >= 0; --i) { // @10
            int lake = rains[i]; // @11
            if (lake > 0) { // @12
                next[i] = last.contains(lake) ? last[lake] : n; // @13
                last[lake] = i; // @14
            }
        }
        priority_queue<int,vector<int>,greater<int>> heap; // @17
        for (int i = 0; i < n; ++i) { // @18
            if (!heap.empty() && heap.top() <= i) { // @19
                return {}; // @20
            }
            int lake = rains[i]; // @22
            if (lake > 0) { // @23
                out[i] = -1; // @24
                if (next[i] < n) { // @25
                    heap.push(next[i]); // @26
                }
            }
            else { // @29
                if (heap.empty()) { // @30
                    out[i] = 1; // @31
                }
                else { // @33
                    int deadline = heap.top(); heap.pop(); // @34
                    out[i] = rains[deadline]; // @35
                }
            }
        }
        return out; // @39
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=24,"数据尺寸无效。");
for(int x:a) in.range(x,0,1000000000);
return s.avoidFlood(a);
