class Solution {
public:
    vector<int> corpFlightBookings(vector<vector<int>>& bookings, int n) { // @5
        vector<int> result = vector<int>(n); // @6
        for (const auto& request : bookings) { // @7
            int first = request[0]; // @8
            int last = request[1]; // @9
            for (int flight = first; flight < last + 1; ++flight) { // @10
                result[flight - 1] += request[2]; // @11
            }
        }
        return result; // @14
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
