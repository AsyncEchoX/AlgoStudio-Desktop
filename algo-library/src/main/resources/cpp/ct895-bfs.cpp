class Solution {
public:
    int minDays(int n) { // @5
        int days = 0; // @6
        deque<int> queue; // @7
        unordered_set<int> seen; // @8
        queue.push_back(n); // @9
        seen.insert(n); // @10
        while (!queue.empty()) { // @11
            int count = int(queue.size()); // @12
            for (int i = 0; i < count; ++i) { // @13
                int x = queue.front(); queue.pop_front(); // @14
                if (x == 0) { // @15
                    return days; // @16
                }
                for (int d = 1; d <= 3; ++d) { // @18
                    if (x % d == 0) { // @19
                        int next = d == 1 ? x - 1 : x / d; // @20
                        if (!seen.count(next)) { // @21
                            seen.insert(next); // @22
                            queue.push_back(next); // @23
                        }
                    }
                }
            }
            ++days; // @28
        }
        return -1; // @30
    }
};
%%
int a=in.range(in.num(),1,2000000000);
return s.minDays(a);
