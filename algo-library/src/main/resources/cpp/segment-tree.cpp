class Solution {
public:
    class NumArray { // @5 线段树节点记录一段连续区间的和
        int n; // @6
        vector<long long> sum; // @7 区间和使用 64 位
    public:
        explicit NumArray(const vector<int>& a) { // @9 从根开始递归建树
            n = int(a.size()); // @10
            sum.assign(4 * n, 0); // @11 为隐式树下标预留足够空间
            build(1, 0, n, a); // @12
        }

        void build(int p, int l, int r, const vector<int>& a) { // @15 维护左闭右开区间
            if (r - l == 1) { // @16
                sum[p] = a[l]; // @17
            } else { // @18
                int mid = l + (r - l) / 2; // @19
                build(2 * p, l, mid, a); // @20
                build(2 * p + 1, mid, r, a); // @21
                sum[p] = sum[2*p] + sum[2*p+1]; // @22
            }
            return; // @24
        }

        void update(int index, int val) { // @27 以根为起点更新一个元素
            set(1, 0, n, index, val); // @28
        }

        void set(int p, int l, int r, int i, int val) { // @31 只进入包含修改点的子树
            if (r - l == 1) { // @32
                sum[p] = val; // @33
            } else { // @34
                int mid = l + (r - l) / 2; // @35
                if (i < mid) set(2*p, l, mid, i, val); // @36
                else set(2*p+1, mid, r, i, val); // @37
                sum[p] = sum[2*p] + sum[2*p+1]; // @38
            }
            return; // @40
        }

        long long range(int left, int right) const { // @43 把请求转换成左闭右开区间
            long long ans = query(1, 0, n, left, right + 1); // @44
            return ans; // @45
        }

        long long query(int p, int l, int r, int ql, int qr) const { // @48 递归汇总相交部分
            if (ql <= l && r <= qr) { // @49
                return sum[p]; // @50
            }
            int mid = l + (r - l) / 2; // @52
            long long ans = 0; // @53
            if (ql < mid) ans += query(2*p, l, mid, ql, qr); // @54
            if (mid < qr) ans += query(2*p+1, mid, r, ql, qr); // @55
            return ans; // @56
        }

        int sumRange(int left, int right) const { // @59 保留题库要求的 int 接口
            long long value = range(left, right); // 先计算完整的 64 位区间和
            if (value < INT_MIN || value > INT_MAX) throw overflow_error("区间和超出 int 范围"); // 提前检查窄化是否安全
            return int(value); // @60 检查通过才转换为 int
        }
    };

    vector<long long> apply(const vector<int>& nums, const vector<vector<int>>& ops) { // @64 对同一个结构交替修改和查询
        NumArray a(nums); // @65
        vector<long long> out; // @66 输出保留 64 位精度
        for (const auto& op : ops) { // @67
            if (op[0] == 1) a.update(op[1], op[2]); // @68
            else out.push_back(a.range(op[1], op[2])); // @69
        }
        return out; // @71
    }
};
%%
auto nums = in.ints();
in.check(nums.size() >= 1 && nums.size() <= 16, "请输入 1 至 16 个数");
auto ops = in.grid();
in.check(ops.size() <= 30, "最多演示 30 次操作");
for (const auto& op : ops) {
    in.check(op.size() == 3 && (op[0] == 0 || op[0] == 1), "求和用 0 l r，赋值用 1 i x");
    in.range(op[1], 0, int(nums.size()) - 1);
    if (op[0] == 0) in.range(op[2], op[1], int(nums.size()) - 1);
}
return s.apply(nums, ops);
