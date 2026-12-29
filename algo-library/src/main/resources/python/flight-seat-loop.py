class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def corpFlightBookings(self, bookings: list[list[int]], n: int) -> list[int]:  # @5
        result = [0] * n  # @6
        for request in bookings:  # @7
            first = request[0]  # @8
            last = request[1]  # @9
            for flight in range(first, last + 1):  # @10
                result[flight - 1] += request[2]  # @11
        return result  # @14
# %%
def solve(data, s):
    bookings = data.grid()
    n = data.num()
    data.check(1 <= n and n <= 48, "n 取值为 1 至 48。")
    data.check(len(bookings) <= 32, "至多接受 32 条预订。")
    for request in bookings:
        data.check(len(request) == 3 and (1 <= request[0] and request[0] <= request[1] and request[1] <= n) and (1 <= request[2] and request[2] <= 1000000), "每项为起点、终点、座位数，编号不能越界，座位数在 1 至一百万之间。")
    return s.corpFlightBookings(bookings, n)
