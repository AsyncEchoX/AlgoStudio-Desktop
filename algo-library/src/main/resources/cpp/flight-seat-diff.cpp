class Solution {
public:
    vector<int> corpFlightBookings(vector<vector<int>>& bookings, int n) { // @5
        vector<int> result = vector<int>(n); // @6
        for (const auto& request : bookings) { // @7
            int left = request[0] - 1; // @8
            int stop = request[1]; // @9
            int seats = request[2]; // @10
            result[left] += seats; // @11
            if (stop < n) { // @12
                result[stop] -= seats; // @13
            }
        }
        for (int i = 1; i < n; ++i) { // @16
            result[i] += result[i - 1]; // @17
        }
        return result; // @19
    }
};
%%
auto bookings = in.grid();
auto n = in.num();
in.check(1 <= n && n <= 48, "n 取值为 1 至 48。"s);
in.check(int(bookings.size()) <= 32, "至多接受 32 条预订。"s);
for (const auto& request : bookings) {
    in.check(int(request.size()) == 3 && (1 <= request[0] && request[0] <= request[1] && request[1] <= n) && (1 <= request[2] && request[2] <= 1000000), "每项为起点、终点、座位数，编号不能越界，座位数在 1 至一百万之间。"s);
}
return s.corpFlightBookings(bookings, n);
