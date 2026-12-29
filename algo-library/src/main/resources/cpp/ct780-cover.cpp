class Solution {
public:
    int tilingRectangle(int n, int m) { // @5
        int width = min(n, m); // @6
        int height = max(n, m); // @7
        vector<vector<int>> stack; // @8
        stack.push_back(vector<int>(height + 1)); // @9
        int full = (1 << width) - 1; // @10
        int best = width * height; // @11
        while (!stack.empty()) { // @12
            vector<int> state = stack.back(); stack.pop_back(); // @13
            int used = state[height]; // @14
            int r = 0; // @15
            while (r < height && state[r] == full) { // @16
                ++r; // @17
            }
            if (r == height) { // @19
                best = min(best, used); // @20
            } else { // @21
                int empty = 0; // @22
                for (int j = r; j < height; ++j) { // @23
                    empty += width - popcount(unsigned(state[j])); // @24
                }
                int sideMax = min(width, height - r); // @26
                if ((best - used - 1) * sideMax * sideMax >= empty) { // @27
                    int c = 0; // @28
                    while ((state[r] & (1 << c)) != 0) { // @29
                        ++c; // @30
                    }
                    int limit = min(width - c, height - r); // @32
                    for (int side = 1; side <= limit; ++side) { // @33
                        int mask = ((1 << side) - 1) << c; // @34
                        bool free = true; // @35
                        for (int j = r; j < r + side; ++j) { // @36
                            if ((state[j] & mask) != 0) { // @37
                                free = false; // @38
                            }
                        }
                        if (!free) { // @41
                            break; // @42
                        }
                        vector<int> next = state; // @44
                        for (int j = r; j < r + side; ++j) { // @45
                            next[j] |= mask; // @46
                        }
                        next[height] = used + 1; // @48
                        stack.push_back(next); // @49
                    }
                }
            }
        }
        return best; // @54
    }
};
%%
int a=in.range(in.num(),1,13);
int b=in.range(in.num(),1,13);
return s.tilingRectangle(a, b);
