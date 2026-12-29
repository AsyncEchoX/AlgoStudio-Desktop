class Solution {
public:
    vector<string> printKMoves(int k) { // @5
        int size = 2 * k + 1; // @6
        int r = k; // @7
        int c = k; // @8
        int d = 0; // @9
        string dirs = "RDLU"; // @10
        vector<int> dr = {0,1,0,-1}; // @11
        vector<int> dc = {1,0,-1,0}; // @12
        int top = k; // @13
        int bottom = k; // @14
        int left = k; // @15
        int right = k; // @16
        unordered_set<int> black; // @17
        for (int i = 0; i < k; ++i) { // @18
            int key = r * size + c; // @19
            if (black.count(key)) { // @20
                black.erase(key); // @21
                d = (d + 3) % 4; // @22
            }
            else { // @24
                black.insert(key); // @25
                d = (d + 1) % 4; // @26
            }
            r += dr[d]; // @28
            c += dc[d]; // @29
            top = min(top, r); // @30
            bottom = max(bottom, r); // @31
            left = min(left, c); // @32
            right = max(right, c); // @33
        }
        vector<string> out; // @35
        for (int x = top; x < bottom + 1; ++x) { // @36
            string row; // @37
            for (int y = left; y < right + 1; ++y) { // @38
                char ch = '_'; // @39
                if (x == r && y == c) { // @40
                    ch = dirs[d]; // @41
                }
                else { // @43
                    if (black.count(x * size + y)) { // @44
                        ch = 'X'; // @45
                    }
                }
                row.push_back(ch); // @48
            }
            out.push_back(row); // @50
        }
        return out; // @52
    }
};
%%
int k=in.range(in.num(),0,32);
return s.printKMoves(k);
