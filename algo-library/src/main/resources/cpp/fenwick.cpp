class Solution {
public:
    class NumArray { // @5 用树状数组保存前缀分块
        vector<int> nums; // @6 保存原值，以便把赋值换算为增量
        vector<long long> bit; // @7 用 64 位保存分块和
    public:
        explicit NumArray(const vector<int>& input) { // @9 线性建立树状数组
            nums = input; // @10 复制输入，保留当前每一项的值
            bit.assign(nums.size() + 1, 0); // @11 从 1 开始编号，0 号位不用
            for (int i = 1; i < int(bit.size()); ++i) { // @12
                bit[i] += nums[i - 1]; // @13
                int parent = i + (i & -i); // @14
                if (parent < int(bit.size())) { // @15
                    bit[parent] += bit[i]; // @16
                }
            }
            return; // @19
        }

        void update(int index, int val) { // @22 把一项的值替换为 val
            long long delta = static_cast<long long>(val) - nums[index]; // @23 先扩宽到 64 位再作差
            nums[index] = val; // @24
            for (int i = index + 1; i < int(bit.size()); i += i & -i) { // @25
                bit[i] += delta; // @26
            }
        }

        long long prefix(int k) const { // @30 计算前 k 个元素之和
            long long sum = 0; // @31
            for (int i = k; i > 0; i -= i & -i) { // @32
                sum += bit[i]; // @33
            }
            return sum; // @35
        }

        long long range(int left, int right) const { // @38 查询闭区间
            long long a = prefix(right + 1); // @39
            long long b = prefix(left); // @40
            return a - b; // @41
        }

        int sumRange(int left, int right) const { // @44 保留题库要求的 int 接口
            long long value = range(left, right); // 先计算完整的 64 位区间和
            if (value < INT_MIN || value > INT_MAX) throw overflow_error("区间和超出 int 范围"); // 提前检查窄化是否安全
            return int(value); // @45 检查通过才转换为 int
        }
    };

    vector<long long> apply(const vector<int>& nums, const vector<vector<int>>& ops) { // @48 对同一个结构交替修改和查询
        NumArray a(nums); // @49
        vector<long long> out; // @50 输出保留 64 位精度
        for (const auto& op : ops) { // @51
            if (op[0] == 1) a.update(op[1], op[2]); // @52
            else out.push_back(a.range(op[1], op[2])); // @53
        }
        return out; // @55
    }
};
%%
auto nums = in.ints();
in.check(nums.size() >= 1 && nums.size() <= 32, "请输入 1 至 32 个数");
auto ops = in.grid();
in.check(ops.size() <= 30, "最多演示 30 次操作");
for (const auto& op : ops) {
    in.check(op.size() == 3 && (op[0] == 0 || op[0] == 1), "求和用 0 l r，赋值用 1 i x");
    in.range(op[1], 0, int(nums.size()) - 1);
    if (op[0] == 0) in.range(op[2], op[1], int(nums.size()) - 1);
}
return s.apply(nums, ops);
