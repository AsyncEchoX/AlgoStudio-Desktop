class Solution {
public:
    int slidingPuzzle(vector<vector<int>>& board) { // @5
        string initial; // @6
        for (int k = 0; k < 6; ++k) { // @7
            initial += char(48 + board[k / 3][k % 3]); // @8
        }
        int inv = 0; // @10
        for (int i = 1; i < 6; ++i) { // @11
            for (int j = 0; j < i; ++j) { // @12
                if (initial[i] != '0' && initial[j] > initial[i]) { // @13
                    inv += 1; // @14
                }
            }
        }
        if (inv % 2 != 0) { // @18
            return -1; // @19
        }
        vector<vector<int>> next = {{1,3},{0,2,4},{1,5},{0,4},{1,3,5},{2,4}}; // @21
        if (initial == "123450") { // @22
            return 0; // @23
        }
        vector<string> front = {initial}; // @25
        vector<string> back = {"123450"}; // @26
        unordered_set<string> seen = {initial, "123450"}; // @27
        int steps = 0; // @28
        while (!front.empty() && !back.empty()) { // @29
            steps += 1; // @30
            vector<string> layer; // @31
            unordered_set<string> target(back.begin(),back.end()); // @32
            for (auto state : front) { // @33
                int hole = int(state.find('0')); // @34
                for (int p : next[hole]) { // @35
                    string a = state; // @36
                    a[hole] = a[p]; // @37
                    a[p] = '0'; // @38
                    string child = a; // @39
                    if (target.contains(child)) { // @40
                        return steps; // @41
                    }
                    if (!seen.contains(child)) { // @43
                        seen.insert(child); // @44
                        layer.push_back(child); // @45
                    }
                }
            }
            front = back; // @49
            back = layer; // @50
        }
        return -1; // @52
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 3 && a[0].size() <= 3, "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, 0, 5);
in.check(a.size()==2 && a[0].size()==3 && set<int>{a[0][0],a[0][1],a[0][2],a[1][0],a[1][1],a[1][2]}.size()==6,"需要六个不同数字。");
return s.slidingPuzzle(a);
