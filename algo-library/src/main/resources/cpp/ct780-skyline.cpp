class Solution {
public:
    int tilingRectangle(int n, int m) { // @5
        int width = min(n, m); // @6
        int height = max(n, m); // @7
        deque<vector<int>> queue; // @8
        unordered_set<long long> seen; // @9
        queue.push_back(vector<int>(width)); // @10
        seen.insert(0); // @11
        int used = 0; // @12
        while (!queue.empty()) { // @13
            int count = int(queue.size()); // @14
            for (int p = 0; p < count; ++p) { // @15
                vector<int> h = queue.front(); queue.pop_front(); // @16
                int x = 0; // @17
                for (int j = 1; j < width; ++j) { // @18
                    if (h[j] < h[x]) { // @19
                        x = j; // @20
                    }
                }
                int y = h[x]; // @23
                if (y == height) { // @24
                    return used; // @25
                }
                int limit = min(width - x, height - y); // @27
                for (int side = 1; side <= limit; ++side) { // @28
                    if (h[x + side - 1] != y) { // @29
                        break; // @30
                    }
                    vector<int> next = h; // @32
                    for (int j = x; j < x + side; ++j) { // @33
                        next[j] += side; // @34
                    }
                    long long code = 0; // @36
                    long long rev = 0; // @37
                    for (int j = 0; j < width; ++j) { // @38
                        code = (code << 4) + next[j]; // @39
                        rev = (rev << 4) + next[width - j - 1]; // @40
                    }
                    long long key = min(code, rev); // @42
                    if (!seen.count(key)) { // @43
                        seen.insert(key); // @44
                        queue.push_back(next); // @45
                    }
                }
            }
            ++used; // @49
        }
        return -1; // @51
    }
};
%%
int a=in.range(in.num(),1,13);
int b=in.range(in.num(),1,13);
return s.tilingRectangle(a, b);
