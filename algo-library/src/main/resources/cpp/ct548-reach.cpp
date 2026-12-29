class Solution {
public:
    int movingCount(int m, int n, int k) { // @5
        vector<vector<int>> board(m, vector<int>(n)); // @6
        for (int r = 0; r < m; ++r) { // @7
            for (int c = 0; c < n; ++c) { // @8
                int sum = r / 10 + r % 10 + c / 10 + c % 10; // @9
                board[r][c] = sum > k ? -1 : 0; // @10
            }
        }
        vector<int> delta = {-1, 0, 1, 0, -1}; // @13
        deque<int> q; // @14
        board[0][0] = 1; // @15
        q.push_back(0); // @16
        int total = 1; // @17
        while (!q.empty()) { // @18
            int id = q.front(); q.pop_front(); // @19
            for (int p = 0; p < 4; ++p) { // @20
                int r = id / n + delta[p]; // @21
                int c = id % n + delta[p+1]; // @22
                if (r >= 0 && r < m && c >= 0 && c < n && board[r][c] == 0) { // @23
                    board[r][c] = 1; // @24
                    q.push_back(r * n + c); // @25
                    ++total; // @26
                }
            }
        }
        return total; // @30
    }
};
%%
auto a = in.ints();
in.check(a.size() == 3, "请输入行数、列数和数位和上限。");
return s.movingCount(in.range(a[0], 1, 12), in.range(a[1], 1, 12), in.range(a[2], 0, 20));
