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
        deque<string> q{initial}; // @22
        unordered_map<string,int> dist; // @23
        dist[initial] = 0; // @24
        while (!q.empty()) { // @25
            string state = q.front(); q.pop_front(); // @26
            int steps = dist[state]; // @27
            if (state == "123450") { // @28
                return steps; // @29
            }
            int hole = int(state.find('0')); // @31
            for (int p : next[hole]) { // @32
                string a = state; // @33
                a[hole] = a[p]; // @34
                a[p] = '0'; // @35
                string child = a; // @36
                if (!dist.contains(child)) { // @37
                    dist[child] = steps+1; // @38
                    q.push_back(child); // @39
                }
            }
        }
        return -1; // @43
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 3 && a[0].size() <= 3, "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, 0, 5);
in.check(a.size()==2 && a[0].size()==3 && set<int>{a[0][0],a[0][1],a[0][2],a[1][0],a[1][1],a[1][2]}.size()==6,"需要六个不同数字。");
return s.slidingPuzzle(a);
